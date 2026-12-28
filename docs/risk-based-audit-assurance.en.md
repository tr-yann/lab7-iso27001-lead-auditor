# Risk-Based Audit and Assurance Reference Model

[Version française](risk-based-audit-assurance.fr.md)

## Purpose and boundaries

This bilingual extension adds a deterministic Python reference model to the fictional ISO/IEC 27001:2022 audit exercise. It is an educational example, not a production audit-management system, certification tool, legal opinion or evidence repository. Use synthetic data only. It does not establish conformity with a standard or regulation. Existing audit plans, risk-control matrices, sampling guidance, findings and reports remain the workpapers; the code adds independently testable scoring and lifecycle logic.

## Risk model

Each audit-universe item records an owner, business criticality, impact, likelihood, control effectiveness and last-assurance date. Ratings use a 1-to-5 scale; a missing assurance date is stale.

- Inherent risk = (impact x likelihood / 25) x 100.
- Control effectiveness is 1 (ineffective) to 5 (strong).
- Control adjustment = 0.2 + 0.8 x ((5 - effectiveness) / 4).
- Residual risk = inherent risk x control adjustment.

The adjustment ranges from 1.0 to 0.2, so stronger controls reduce modelled residual risk without reducing it to zero. This is a prioritisation heuristic, not a loss estimate or replacement for a documented risk assessment.

Assurance freshness is separate: min(age in days / stale threshold, 1) x 100. Default priority weights are residual risk 60%, criticality 25%, freshness 15%; weights must total 100%. The default stale threshold is 365 days. Calibrate all values to the audit universe and risk appetite. A completed audit refreshes only the assurance date; it does not silently reduce risk factors.

## Lifecycle and findings

Phases advance sequentially: planning to fieldwork requires scope, objectives, criteria and an approved plan; fieldwork to findings drafting requires reviewed tests linked to evidence; findings drafting to reporting requires an owner, due date, auditor recommendation and recorded management response for each finding; reporting to follow-up requires an approved report, opinion and conclusion; follow-up to closure requires verified remediation or valid formal risk acceptance for every finding.

The model distinguishes open, remediation pending validation, verified remediation and accepted risk. Verified remediation requires validation evidence. Risk acceptance requires a risk owner, rationale, approval reference, defined scope and future expiry/review date. Management owns risk acceptance; auditors do not accept risks on management's behalf. Record disagreement or non-response explicitly; never fabricate a management response.

## Traceability and limitations

The event helper creates a hash-linked change history. It can detect inconsistent edits when compared with a trusted copy, but it does not authenticate actors, provide non-repudiation, prevent full-log rewriting or protect user-controlled storage. Actor identity is caller-supplied. This is not a tamper-proof audit trail or authoritative enterprise evidence.

JSON import/export uses a versioned schema, a 1 MB limit, duplicate-key detection, strict field allowlists, type/range checks, ISO dates and unique IDs. The package does not persist records, provide access control, encrypt evidence, implement retention/deletion or support multi-user concurrency. Do not store personal data, credentials, production configuration or confidential evidence in this public repository. Any future UI must use safe DOM APIs and text nodes, not concatenate untrusted data into HTML or inline event handlers.

The package has no third-party runtime dependencies. CI validation tools do not imply that a future browser interface works offline.

## Validation

From the repository root:

```bash
python -m pytest -q
ruff check audit_assurance tests
ruff format --check audit_assurance tests
```

Tests cover score direction, assurance freshness, lifecycle gates, finding dispositions, risk acceptance, assurance-date updates, strict JSON import/export and hash-chain integrity. Passing tests demonstrate only this reference model, not audit effectiveness or regulatory compliance.

## Portfolio boundaries

Use Lab 1 for DORA/NIS2 applicability, Lab 8 for vulnerability management, Lab 11 for OT/ICS context and Lab 14 for enterprise IT governance. Keep Lab 7 focused on audit methodology, evidence, testing, findings, assurance and follow-up.


## CSV and print-ready report output

The standard-library CSV adapter validates an exact header and row types. Spreadsheet-facing exports prefix formula-leading text values (=, +, - or @) with an apostrophe to reduce formula-injection risk. The adapter reverses that specific prefix on import; therefore JSON is preferred where exact preservation of such leading text is required. Do not treat CSV as an evidence repository.

`render_audit_report` creates a deterministic Markdown report containing scope, risk rationale, procedures, evidence references, findings, auditor recommendations, management responses, opinion, conclusion and limitations. Markup-sensitive text is escaped. Review the report before external distribution and verify that evidence references point to authorised records.
