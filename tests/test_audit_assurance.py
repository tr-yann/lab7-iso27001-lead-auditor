import json
from datetime import date, datetime, timezone

import pytest

from audit_assurance import (
    AuditItem, EvidenceRecord, Finding, RiskWeights, TransitionError, append_event,
    create_evidence_record, verify_evidence_integrity,
    export_audit_universe, import_audit_universe, record_assurance_completion,
    score_item, validate_finding, validate_transition, verify_chain,
)

TODAY = date(2026, 12, 27)


def item(control=3, assured=date(2025, 12, 27)):
    return AuditItem("SYS-01", "Finance platform", "Platform owner", 5, 5, 4, control, assured)


def finding(status="open", **updates):
    values = {
        "finding_id": "F-01", "status": status, "owner": "Service owner",
        "due_date": date(2027, 1, 31), "auditor_recommendation": "Review privileged access.",
        "management_response": "Management accepts the recommendation.",
    }
    values.update(updates)
    return Finding(**values)


def test_control_effectiveness_reduces_residual_risk_without_changing_inherent_risk():
    weak, strong = score_item(item(1), TODAY), score_item(item(5), TODAY)
    assert strong["residual_risk"] < weak["residual_risk"]
    assert strong["inherent_risk"] == weak["inherent_risk"]
    assert strong["control_adjustment"] == 0.2


def test_weights_and_rating_types_are_validated():
    with pytest.raises(ValueError, match="sum to 1.0"):
        RiskWeights(0.5, 0.2, 0.2)
    with pytest.raises(ValueError, match="impact"):
        AuditItem("A", "System", "Owner", 3, 2.5, 3, 3, None)
    with pytest.raises(ValueError, match="impact"):
        AuditItem("A", "System", "Owner", 3, True, 3, 3, None)


def test_assurance_freshness_changes_priority_not_residual_risk():
    recent = score_item(item(3, date(2026, 12, 1)), TODAY)
    stale = score_item(item(3, date(2024, 12, 1)), TODAY)
    assert recent["residual_risk"] == stale["residual_risk"]
    assert stale["priority_score"] > recent["priority_score"]
    assert stale["assurance_stale"] is True
    assert score_item(item(3, None), TODAY)["assurance_stale"] is True


def test_invalid_stale_threshold_and_future_assurance_date_are_rejected():
    with pytest.raises(ValueError, match="positive integer"):
        score_item(item(), TODAY, 0)
    with pytest.raises(ValueError, match="after the scoring date"):
        score_item(item(3, date(2027, 1, 1)), TODAY)


def test_phase_order_and_planning_gate():
    with pytest.raises(TransitionError, match="one step at a time"):
        validate_transition("planning", "reporting", {}, TODAY)
    with pytest.raises(TransitionError, match="scope"):
        validate_transition("planning", "fieldwork", {}, TODAY)
    validate_transition("planning", "fieldwork", {
        "scope": "ERP", "objectives": "Access", "criteria": "Policy", "plan_approved": True,
    }, TODAY)


def test_fieldwork_gate_requires_reviewed_evidence():
    with pytest.raises(TransitionError, match="reviewed and linked"):
        validate_transition("fieldwork", "findings_drafting", {"tests": [{"reviewed": True}]}, TODAY)
    validate_transition("fieldwork", "findings_drafting", {
        "tests": [{"reviewed": True, "evidence_ref": "EV-01"}],
    }, TODAY)


def test_reporting_gate_requires_owner_date_recommendation_and_response():
    with pytest.raises(TransitionError, match="management response"):
        validate_transition("findings_drafting", "reporting", {"findings": [finding(management_response="")]}, TODAY)


def test_follow_up_gate_requires_approved_report_opinion_and_conclusion():
    with pytest.raises(TransitionError, match="approved audit report"):
        validate_transition("reporting", "follow_up", {}, TODAY)
    validate_transition("reporting", "follow_up", {
        "report_approved": True, "opinion": "Qualified", "conclusion": "Some actions remain open.",
    }, TODAY)


def test_closure_requires_verified_remediation_or_valid_risk_acceptance():
    with pytest.raises(TransitionError, match="not resolved"):
        validate_transition("follow_up", "closed", {"findings": [finding()]}, TODAY)
    with pytest.raises(TransitionError, match="validation evidence"):
        validate_finding(finding("verified_remediation"), TODAY)
    validate_finding(finding("verified_remediation", remediation_evidence="TEST-01"), TODAY)
    accepted = finding(
        "accepted_risk", risk_owner="CFO", acceptance_rationale="Within tolerance.",
        acceptance_approval_ref="COMMITTEE-12", acceptance_scope="ERP reporting",
        acceptance_expires_on=date(2027, 6, 30),
    )
    validate_transition("follow_up", "closed", {"findings": [accepted]}, TODAY)


def test_expired_or_incomplete_risk_acceptance_is_rejected():
    with pytest.raises(TransitionError, match="accountable risk owner"):
        validate_finding(finding("accepted_risk"), TODAY)
    expired = finding(
        "accepted_risk", risk_owner="CFO", acceptance_rationale="Accepted",
        acceptance_approval_ref="APR-1", acceptance_scope="ERP", acceptance_expires_on=TODAY,
    )
    with pytest.raises(TransitionError, match="expired or due"):
        validate_finding(expired, TODAY)


def test_assurance_refresh_does_not_change_risk_factors():
    original = {"item_id": "SYS-01", "impact": 5, "likelihood": 4, "control_effectiveness": 2}
    updated = record_assurance_completion(original, TODAY)
    assert updated["last_assured"] == TODAY.isoformat()
    assert {key: updated[key] for key in original} == original


def test_json_round_trip_and_strict_validation():
    raw = export_audit_universe([item()])
    assert import_audit_universe(raw) == [item()]
    with pytest.raises(ValueError, match="exactly the documented fields"):
        import_audit_universe('{"schema_version":1,"items":[{"extra":true}]}')
    with pytest.raises(ValueError, match="duplicate JSON key"):
        import_audit_universe('{"schema_version":1,"schema_version":1,"items":[]}')
    payload = json.loads(raw)
    payload["items"][0]["impact"] = True
    with pytest.raises(ValueError, match="must be an integer"):
        import_audit_universe(json.dumps(payload))


def test_json_rejects_duplicate_ids_and_oversized_payloads():
    payload = json.loads(export_audit_universe([item()]))
    payload["items"].append(payload["items"][0])
    with pytest.raises(ValueError, match="duplicate item_id"):
        import_audit_universe(json.dumps(payload))
    with pytest.raises(ValueError, match="1 MB"):
        import_audit_universe(" " * 1_000_001)


def test_hash_chain_detects_edit_but_does_not_authenticate_actor():
    events = append_event([], "auditor", "2026-12-27T10:00:00Z", "finding", "F-01", "status", "open", "verified")
    events = append_event(events, "reviewer", "2026-12-27T11:00:00Z", "finding", "F-01", "review", None, "accepted")
    assert verify_chain(events)
    changed = [dict(event) for event in events]
    changed[0]["actor"] = "forged"
    assert not verify_chain(changed)


def test_csv_round_trip_and_spreadsheet_formula_hardening():
    from audit_assurance import export_audit_universe_csv, import_audit_universe_csv

    record = AuditItem("SYS-CSV", "=HYPERLINK(1)", "Owner", 4, 3, 2, 5, date(2026, 1, 1))
    exported = export_audit_universe_csv([record])
    assert "'=HYPERLINK(1)" in exported
    assert import_audit_universe_csv(exported) == [record]


def test_csv_rejects_wrong_headers_and_invalid_values():
    from audit_assurance import import_audit_universe_csv

    newline = chr(10)
    with pytest.raises(ValueError, match="header"):
        import_audit_universe_csv("id,name" + newline + "1,system" + newline)
    header = ",".join([
        "item_id", "name", "owner", "business_criticality", "impact", "likelihood",
        "control_effectiveness", "last_assured",
    ])
    invalid_row = "A,System,Owner,high,3,3,3,2026-01-01"
    with pytest.raises(ValueError, match="invalid score"):
        import_audit_universe_csv(header + newline + invalid_row + newline)


def test_print_report_includes_required_sections_and_escapes_markup():
    from audit_assurance import render_audit_report

    report = {
        "audit_id": "AUD-01", "title": "Synthetic assurance report",
        "scope": "<script>alert(1)</script>", "risk_rationale": "High business impact",
        "procedures": ["Sampled privileged access"], "evidence_refs": ["EV-01"],
        "findings": [finding()], "opinion": "Qualified", "conclusion": "Remediation is pending.",
        "limitations": ["Synthetic training evidence only"],
    }
    output = render_audit_report(report)
    for section in ("Scope", "Risk rationale", "Procedures", "Evidence references",
                    "Findings", "Audit opinion", "Conclusion", "Limitations"):
        assert f"## {section}" in output
    assert "&lt;script&gt;" in output
    assert "<script>" not in output
    assert "Management accepts the recommendation." in output


def test_print_report_rejects_missing_required_sections():
    from audit_assurance import render_audit_report

    with pytest.raises(ValueError, match="missing required field"):
        render_audit_report({})


def test_evidence_manifest_records_digest_and_detects_content_change():
    payload = b"synthetic privileged-access review evidence"
    record = create_evidence_record(
        evidence_id="EV-2026-001",
        control_reference="A.5.18",
        source_system="Identity governance platform",
        collected_by="Internal auditor",
        collected_at=datetime(2026, 12, 27, 10, 30, tzinfo=timezone.utc),
        media_type="application/pdf",
        classification="confidential",
        retention_until=date(2031, 12, 27),
        content=payload,
        limitations="Synthetic evidence; source authenticity not independently verified.",
    )
    assert verify_evidence_integrity(record, payload)
    assert not verify_evidence_integrity(record, payload + b" altered")
    assert len(record.content_sha256) == 64


def test_evidence_manifest_rejects_naive_timestamp_and_empty_payload():
    with pytest.raises(ValueError, match="timezone-aware"):
        EvidenceRecord(
            evidence_id="EV-1",
            control_reference="A.5.18",
            source_system="IAM",
            collected_by="Auditor",
            collected_at=datetime(2026, 12, 27, 10, 30),
            media_type="application/pdf",
            classification="confidential",
            retention_until=date(2031, 12, 27),
            content_sha256="a" * 64,
        )
    with pytest.raises(ValueError, match="non-empty bytes"):
        create_evidence_record(
            evidence_id="EV-1",
            control_reference="A.5.18",
            source_system="IAM",
            collected_by="Auditor",
            collected_at=datetime(2026, 12, 27, 10, 30, tzinfo=timezone.utc),
            media_type="application/pdf",
            classification="confidential",
            retention_until=date(2031, 12, 27),
            content=b"",
        )
