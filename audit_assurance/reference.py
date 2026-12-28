"""Deterministic scoring, workflow gates, strict JSON and traceability examples."""
from __future__ import annotations

import hashlib
import json
import math
import re
from dataclasses import dataclass
from datetime import date, datetime
from typing import Any

MAX_IMPORT_BYTES = 1_000_000
PHASES = ("planning", "fieldwork", "findings_drafting", "reporting", "follow_up", "closed")
ITEM_KEYS = {
    "item_id", "name", "owner", "business_criticality", "impact", "likelihood",
    "control_effectiveness", "last_assured",
}


@dataclass(frozen=True)
class AuditItem:
    item_id: str
    name: str
    owner: str
    business_criticality: int
    impact: int
    likelihood: int
    control_effectiveness: int
    last_assured: date | None

    def __post_init__(self) -> None:
        for field, limit in (("item_id", 64), ("name", 160), ("owner", 120)):
            value = getattr(self, field)
            if not isinstance(value, str) or not value.strip() or len(value) > limit:
                raise ValueError(f"{field} must contain 1 to {limit} non-whitespace characters")
        for field in ("business_criticality", "impact", "likelihood", "control_effectiveness"):
            value = getattr(self, field)
            if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= 5:
                raise ValueError(f"{field} must be an integer from 1 to 5")


@dataclass(frozen=True)
class RiskWeights:
    residual_risk: float = 0.60
    business_criticality: float = 0.25
    assurance_freshness: float = 0.15

    def __post_init__(self) -> None:
        values = (self.residual_risk, self.business_criticality, self.assurance_freshness)
        if any(isinstance(v, bool) or not isinstance(v, (int, float))
               or not math.isfinite(v) or not 0 <= v <= 1 for v in values):
            raise ValueError("weights must be finite numbers between 0 and 1")
        if abs(sum(values) - 1.0) > 1e-9:
            raise ValueError("risk weights must sum to 1.0")


@dataclass(frozen=True)
class Finding:
    finding_id: str
    status: str
    owner: str
    due_date: date | None
    auditor_recommendation: str
    management_response: str
    remediation_evidence: str = ""
    risk_owner: str = ""
    acceptance_rationale: str = ""
    acceptance_approval_ref: str = ""
    acceptance_scope: str = ""
    acceptance_expires_on: date | None = None


class TransitionError(ValueError):
    """Raised when an audit transition lacks mandatory prerequisites."""


def score_item(
    item: AuditItem, as_of: date, stale_after_days: int = 365,
    weights: RiskWeights = RiskWeights(),
) -> dict[str, float | int | bool | str]:
    """Score 1-5 impact, likelihood, criticality and control effectiveness."""
    if isinstance(stale_after_days, bool) or not isinstance(stale_after_days, int) or stale_after_days <= 0:
        raise ValueError("stale_after_days must be a positive integer")
    if item.last_assured is not None and item.last_assured > as_of:
        raise ValueError("last_assured cannot be after the scoring date")
    inherent = item.impact * item.likelihood / 25 * 100
    weakness = (5 - item.control_effectiveness) / 4
    adjustment = 0.2 + 0.8 * weakness
    residual = inherent * adjustment
    criticality = (item.business_criticality - 1) / 4 * 100
    age = stale_after_days if item.last_assured is None else (as_of - item.last_assured).days
    freshness = min(age / stale_after_days, 1.0) * 100
    priority = residual * weights.residual_risk + criticality * weights.business_criticality
    priority += freshness * weights.assurance_freshness
    return {
        "item_id": item.item_id, "inherent_risk": round(inherent, 2),
        "control_adjustment": round(adjustment, 3), "residual_risk": round(residual, 2),
        "criticality_score": round(criticality, 2), "assurance_age_days": age,
        "assurance_freshness_score": round(freshness, 2),
        "assurance_stale": age >= stale_after_days, "priority_score": round(priority, 2),
    }


def validate_finding(finding: Finding, as_of: date) -> None:
    allowed = {"open", "remediation_pending_validation", "verified_remediation", "accepted_risk"}
    if finding.status not in allowed:
        raise TransitionError(f"unsupported finding status: {finding.status}")
    if finding.status == "verified_remediation" and not finding.remediation_evidence.strip():
        raise TransitionError("verified remediation requires validation evidence")
    if finding.status == "accepted_risk":
        required = (
            (finding.risk_owner, "accountable risk owner"),
            (finding.acceptance_rationale, "rationale"),
            (finding.acceptance_approval_ref, "approval reference"),
            (finding.acceptance_scope, "defined scope"),
        )
        for value, label in required:
            if not value.strip():
                raise TransitionError(f"risk acceptance requires {label}")
        if finding.acceptance_expires_on is None or finding.acceptance_expires_on <= as_of:
            raise TransitionError("risk acceptance is expired or due for review")


def validate_transition(current: str, target: str, audit: dict[str, Any], as_of: date) -> None:
    if current not in PHASES or target not in PHASES:
        raise TransitionError("unknown audit phase")
    index = PHASES.index(current)
    if index == len(PHASES) - 1 or PHASES[index + 1] != target:
        raise TransitionError("audit phases must advance one step at a time")
    if target == "fieldwork":
        for key in ("scope", "objectives", "criteria"):
            if not isinstance(audit.get(key), str) or not audit[key].strip():
                raise TransitionError(f"{key} is mandatory before fieldwork")
        if audit.get("plan_approved") is not True:
            raise TransitionError("approved audit plan is required before fieldwork")
    elif target == "findings_drafting":
        tests = audit.get("tests", [])
        if not isinstance(tests, list) or not tests or not all(
            isinstance(t, dict) and t.get("reviewed") is True
            and isinstance(t.get("evidence_ref"), str) and t["evidence_ref"].strip() for t in tests
        ):
            raise TransitionError("every audit test must be reviewed and linked to evidence")
    elif target == "reporting":
        for finding in audit.get("findings", []):
            if not isinstance(finding, Finding):
                raise TransitionError("findings must use validated Finding records")
            if not finding.owner.strip() or finding.due_date is None:
                raise TransitionError("each finding requires an action owner and target date")
            if not finding.auditor_recommendation.strip():
                raise TransitionError("each finding requires an auditor recommendation")
            if not finding.management_response.strip():
                raise TransitionError("each finding requires a recorded management response")
    elif target == "follow_up":
        if audit.get("report_approved") is not True:
            raise TransitionError("approved audit report is required")
        for key in ("opinion", "conclusion"):
            if not isinstance(audit.get(key), str) or not audit[key].strip():
                raise TransitionError(f"audit {key} is required")
    elif target == "closed":
        for finding in audit.get("findings", []):
            if not isinstance(finding, Finding):
                raise TransitionError("findings must use validated Finding records")
            validate_finding(finding, as_of)
            if finding.status not in {"verified_remediation", "accepted_risk"}:
                raise TransitionError(f"finding {finding.finding_id} is not resolved or formally accepted")


def record_assurance_completion(item: dict[str, Any], completed_on: date) -> dict[str, Any]:
    """Refresh the assurance date without modifying underlying risk factors."""
    updated = dict(item)
    updated["last_assured"] = completed_on.isoformat()
    return updated


def _unique_pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def import_audit_universe(raw: str) -> list[AuditItem]:
    if len(raw.encode("utf-8")) > MAX_IMPORT_BYTES:
        raise ValueError("import exceeds the 1 MB size limit")
    try:
        payload = json.loads(raw, object_pairs_hook=_unique_pairs)
    except (json.JSONDecodeError, UnicodeEncodeError) as exc:
        raise ValueError("invalid JSON input") from exc
    if not isinstance(payload, dict) or set(payload) != {"schema_version", "items"}:
        raise ValueError("top-level JSON must contain schema_version and items only")
    if type(payload["schema_version"]) is not int or payload["schema_version"] != 1:
        raise ValueError("unsupported schema version")
    if not isinstance(payload["items"], list):
        raise ValueError("items must be a list")
    result: list[AuditItem] = []
    seen: set[str] = set()
    for row in payload["items"]:
        if not isinstance(row, dict) or set(row) != ITEM_KEYS:
            raise ValueError("each item must contain exactly the documented fields")
        for key in ("item_id", "name", "owner"):
            if not isinstance(row[key], str):
                raise ValueError(f"{key} must be a string")
        for key in ("business_criticality", "impact", "likelihood", "control_effectiveness"):
            if isinstance(row[key], bool) or not isinstance(row[key], int):
                raise ValueError(f"{key} must be an integer")
        raw_date = row["last_assured"]
        if raw_date is not None and not isinstance(raw_date, str):
            raise ValueError("last_assured must be an ISO date string or null")
        try:
            last_assured = date.fromisoformat(raw_date) if raw_date is not None else None
        except ValueError as exc:
            raise ValueError("last_assured must be a valid ISO date") from exc
        item = AuditItem(
            row["item_id"], row["name"], row["owner"], row["business_criticality"],
            row["impact"], row["likelihood"], row["control_effectiveness"], last_assured,
        )
        if item.item_id in seen:
            raise ValueError(f"duplicate item_id: {item.item_id}")
        seen.add(item.item_id)
        result.append(item)
    return result


def export_audit_universe(items: list[AuditItem]) -> str:
    rows = []
    seen: set[str] = set()
    for item in items:
        if item.item_id in seen:
            raise ValueError(f"duplicate item_id: {item.item_id}")
        seen.add(item.item_id)
        rows.append({
            "item_id": item.item_id, "name": item.name, "owner": item.owner,
            "business_criticality": item.business_criticality, "impact": item.impact,
            "likelihood": item.likelihood, "control_effectiveness": item.control_effectiveness,
            "last_assured": item.last_assured.isoformat() if item.last_assured else None,
        })
    return json.dumps({"schema_version": 1, "items": rows}, ensure_ascii=False, sort_keys=True, indent=2)


def _digest(event: dict[str, Any]) -> str:
    body = {key: value for key, value in event.items() if key != "digest"}
    canonical = json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def append_event(
    events: list[dict[str, Any]], actor: str, occurred_at: str, entity_type: str,
    entity_id: str, field: str, before: Any, after: Any,
) -> list[dict[str, Any]]:
    """Actor is caller-supplied; the hash chain is not an authentication mechanism."""
    required = (actor, occurred_at, entity_type, entity_id, field)
    if not all(isinstance(value, str) and value.strip() for value in required):
        raise ValueError("actor, timestamp, entity type, entity ID and field are required")
    event = {
        "sequence": len(events) + 1, "actor": actor, "occurred_at": occurred_at,
        "entity_type": entity_type, "entity_id": entity_id, "field": field,
        "before": before, "after": after,
        "previous_digest": events[-1]["digest"] if events else "0" * 64,
    }
    event["digest"] = _digest(event)
    return [*events, event]


def verify_chain(events: list[dict[str, Any]]) -> bool:
    """Detect inconsistent edits; a party able to rewrite all events can rebuild the chain."""
    previous = "0" * 64
    for index, event in enumerate(events, 1):
        if event.get("sequence") != index or event.get("previous_digest") != previous:
            return False
        if event.get("digest") != _digest(event):
            return False
        previous = event["digest"]
    return True


def export_audit_universe_csv(items: list[AuditItem]) -> str:
    """Export a spreadsheet-hardened CSV; JSON remains the lossless interchange format."""
    import csv
    import io

    output = io.StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow([
        "item_id", "name", "owner", "business_criticality", "impact",
        "likelihood", "control_effectiveness", "last_assured",
    ])
    seen: set[str] = set()
    for item in items:
        if item.item_id in seen:
            raise ValueError(f"duplicate item_id: {item.item_id}")
        seen.add(item.item_id)
        text_fields = (item.item_id, item.name, item.owner)
        safe_fields = tuple("'" + value if value.startswith(("=", "+", "-", "@")) else value for value in text_fields)
        writer.writerow([
            *safe_fields, item.business_criticality, item.impact, item.likelihood,
            item.control_effectiveness, item.last_assured.isoformat() if item.last_assured else "",
        ])
    return output.getvalue()


def import_audit_universe_csv(raw: str) -> list[AuditItem]:
    """Import bounded CSV with an exact header, strict values and unique identifiers."""
    import csv
    import io

    if len(raw.encode("utf-8")) > MAX_IMPORT_BYTES:
        raise ValueError("CSV import exceeds the 1 MB size limit")
    reader = csv.DictReader(io.StringIO(raw, newline=""))
    expected = [
        "item_id", "name", "owner", "business_criticality", "impact",
        "likelihood", "control_effectiveness", "last_assured",
    ]
    if reader.fieldnames != expected:
        raise ValueError("CSV header does not match the documented schema")
    items: list[AuditItem] = []
    for row in reader:
        if None in row or any(value is None for value in row.values()):
            raise ValueError("CSV row has missing or extra columns")
        text_values = [row["item_id"], row["name"], row["owner"]]
        text_values = [
            value[1:] if value.startswith("'") and len(value) > 1 and value[1] in "=+-@" else value
            for value in text_values
        ]
        try:
            scores = [int(row[key]) for key in (
                "business_criticality", "impact", "likelihood", "control_effectiveness"
            )]
            assured = date.fromisoformat(row["last_assured"]) if row["last_assured"] else None
        except ValueError as exc:
            raise ValueError("CSV contains an invalid score or ISO date") from exc
        items.append(AuditItem(*text_values, *scores, assured))
    if len({item.item_id for item in items}) != len(items):
        raise ValueError("CSV contains duplicate item_id values")
    return items


def _report_text(value: Any) -> str:
    """Escape markup-sensitive characters before producing a portable Markdown report."""
    import html

    escaped = html.escape(str(value), quote=True)
    for character in ("\\", "\`", "*", "_", "[", "]", "|"):
        escaped = escaped.replace(character, "\\" + character)
    return escaped.replace("\r", "").replace("\n", " ")


def render_audit_report(report: dict[str, Any]) -> str:
    """Generate a deterministic, print-ready Markdown report from validated report data."""
    required = ("audit_id", "title", "scope", "risk_rationale", "procedures",
                "evidence_refs", "findings", "opinion", "conclusion", "limitations")
    for key in required:
        if key not in report:
            raise ValueError(f"report is missing required field: {key}")
    for key in ("audit_id", "title", "scope", "risk_rationale", "opinion", "conclusion"):
        if not isinstance(report[key], str) or not report[key].strip():
            raise ValueError(f"report field {key} must be a non-empty string")
    for key in ("procedures", "evidence_refs", "findings", "limitations"):
        if not isinstance(report[key], list):
            raise ValueError(f"report field {key} must be a list")
    if not all(isinstance(item, str) for item in report["procedures"] + report["evidence_refs"] + report["limitations"]):
        raise ValueError("procedures, evidence references and limitations must contain strings")
    if not all(isinstance(finding, Finding) for finding in report["findings"]):
        raise ValueError("findings must contain validated Finding records")

    lines = [
        f"# {_report_text(report['title'])}", "",
        f"- **Audit ID:** {_report_text(report['audit_id'])}", "",
        "## Scope", "", _report_text(report["scope"]), "",
        "## Risk rationale", "", _report_text(report["risk_rationale"]), "",
        "## Procedures", "",
    ]
    lines.extend([f"- {_report_text(value)}" for value in report["procedures"]] or ["- No procedures recorded."])
    lines.extend(["", "## Evidence references", ""])
    lines.extend([f"- {_report_text(value)}" for value in report["evidence_refs"]] or ["- No evidence references recorded."])
    lines.extend(["", "## Findings", "",
                  "| ID | Status | Owner | Target date | Auditor recommendation | Management response |",
                  "| --- | --- | --- | --- | --- | --- |"])
    for finding in report["findings"]:
        due = finding.due_date.isoformat() if finding.due_date else "Not set"
        cells = (
            finding.finding_id, finding.status, finding.owner, due,
            finding.auditor_recommendation, finding.management_response,
        )
        lines.append("| " + " | ".join(_report_text(value) for value in cells) + " |")
    if not report["findings"]:
        lines.append("| None recorded | - | - | - | - | - |")
    lines.extend(["", "## Audit opinion", "", _report_text(report["opinion"]), "",
                  "## Conclusion", "", _report_text(report["conclusion"]), "",
                  "## Limitations", ""])
    lines.extend([f"- {_report_text(value)}" for value in report["limitations"]] or ["- No additional limitations recorded."])
    lines.append("")
    return "\\n".join(lines)


@dataclass(frozen=True)
class EvidenceRecord:
    """Metadata-only evidence manifest; the evidence payload remains in its approved repository."""

    evidence_id: str
    control_reference: str
    source_system: str
    collected_by: str
    collected_at: datetime
    media_type: str
    classification: str
    retention_until: date
    content_sha256: str
    limitations: str = ""

    def __post_init__(self) -> None:
        required = (
            ("evidence_id", self.evidence_id, 64),
            ("control_reference", self.control_reference, 120),
            ("source_system", self.source_system, 160),
            ("collected_by", self.collected_by, 120),
            ("media_type", self.media_type, 120),
            ("classification", self.classification, 40),
        )
        for field, value, limit in required:
            if not isinstance(value, str) or not value.strip() or len(value) > limit:
                raise ValueError(f"{field} must contain 1 to {limit} non-whitespace characters")
        if not isinstance(self.collected_at, datetime) or self.collected_at.tzinfo is None:
            raise ValueError("collected_at must be a timezone-aware datetime")
        if self.collected_at.utcoffset() is None:
            raise ValueError("collected_at must have a defined UTC offset")
        if not isinstance(self.retention_until, date):
            raise ValueError("retention_until must be a date")
        if not isinstance(self.content_sha256, str) or not re.fullmatch(r"[0-9a-f]{64}", self.content_sha256):
            raise ValueError("content_sha256 must be a lowercase SHA-256 digest")
        if not isinstance(self.limitations, str):
            raise ValueError("limitations must be a string")


def create_evidence_record(
    evidence_id: str,
    control_reference: str,
    source_system: str,
    collected_by: str,
    collected_at: datetime,
    media_type: str,
    classification: str,
    retention_until: date,
    content: bytes,
    limitations: str = "",
) -> EvidenceRecord:
    """Create a metadata-only SHA-256 manifest for evidence held elsewhere.

    The function never persists or returns the evidence payload. A digest
    detects content changes but does not establish source authenticity,
    collector identity, completeness or legal admissibility.
    """
    if not isinstance(content, bytes) or not content:
        raise ValueError("evidence content must be non-empty bytes")
    return EvidenceRecord(
        evidence_id=evidence_id,
        control_reference=control_reference,
        source_system=source_system,
        collected_by=collected_by,
        collected_at=collected_at,
        media_type=media_type,
        classification=classification,
        retention_until=retention_until,
        content_sha256=hashlib.sha256(content).hexdigest(),
        limitations=limitations,
    )


def verify_evidence_integrity(record: EvidenceRecord, content: bytes) -> bool:
    """Compare evidence bytes with the recorded digest; this is not authentication."""
    if not isinstance(record, EvidenceRecord) or not isinstance(content, bytes):
        raise TypeError("an EvidenceRecord and bytes payload are required")
    return hashlib.sha256(content).hexdigest() == record.content_sha256
