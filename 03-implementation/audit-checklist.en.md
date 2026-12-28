[Lire en Français](audit-checklist_fr.md) | English Version

# ISO 27001:2022 Audit Checklist

**Instructions for the auditor:** Use this checklist as a starting point, not as a fixed list of mandatory evidence. Determine audit criteria, scope, sampling and depth from the audit programme, risk, process maturity and available evidence. Corroborate interviews with records or observation where appropriate. Protect personal and confidential information.

## Clause 6: Planning (Risk Management)

- [ ] **6.1.2 Risk assessment:** Has the organisation defined and applied a risk assessment process with criteria for risk acceptance and repeatable results?
- [ ] **6.1.3 Risk treatment:** Has the organisation selected risk-treatment options, determined necessary controls, prepared a Statement of Applicability (SoA), and produced a risk-treatment plan?
- [ ] **Evidence examples:** Approved methodology and criteria, current risk register, risk-owner decisions, treatment actions, SoA and documented reasons for inclusion or exclusion of controls.
- **Audit note:** ISO/IEC 27001 does not mandate EBIOS RM or a universal 12-month approval cycle. Assess whether the chosen method and review frequency are suitable, applied and supported by records.

## A.5.15: Access Control

- [ ] **Policy and ownership:** Is access control governed by approved rules, assigned responsibilities and defined approval paths?
- [ ] **Least privilege:** Are access rights granted, changed, reviewed and removed according to business need and risk?
- [ ] **Evidence examples:** Access requests and approvals, periodic review records, role/group definitions, joiner-mover-leaver samples and revocation evidence.
- **Sampling example:** Select a recent leaver or role change and trace the request, approval, removal and relevant system evidence. An interview with HR may help identify the sample but is not sufficient evidence on its own.
- **Audit note:** A quarterly review and an Active Directory export are possible evidence sources, not universal requirements. Use authoritative identity sources relevant to the audited environment and assess whether the review cadence is risk-based.

## A.8.2: Privileged Access Rights

- [ ] **Restriction:** Are privileged rights authorised, limited, monitored and reviewed?
- [ ] **Separate use:** Are administrative activities appropriately separated from routine user activity, considering the system and threat model?
- [ ] **Evidence examples:** Privileged-role inventory, named owners, justifications, approvals, authentication controls, activity logs and review records.
- **Audit note:** Do not assume that a fixed number of administrators or a particular account design is required. Assess the organisation's documented control design and operating evidence.

## A.8.15: Logging

- [ ] **Event coverage:** Are relevant events identified, generated, stored and reviewed in accordance with business, security and legal requirements?
- [ ] **Protection and access:** Are logs protected against unauthorised access, alteration, loss and premature deletion?
- [ ] **Evidence examples:** Logging standard, system configuration, retention settings, access permissions, monitoring records, alert investigations and restoration or integrity tests where applicable.
- **Audit note:** Immutable storage is one possible safeguard, not a universal prescribed implementation. Assess whether the selected controls provide appropriate protection and traceability.

## A.8.8: Management of Technical Vulnerabilities

- [ ] **Identification and assessment:** Are technical vulnerabilities identified, assessed for exposure and business impact, prioritised and assigned?
- [ ] **Treatment and verification:** Are remediation, mitigation, exceptions and overdue risks tracked through closure and independently verified where appropriate?
- [ ] **Evidence examples:** Asset inventory, vulnerability reports, risk-based prioritisation, remediation tickets, exception approvals and retest evidence.
- **Audit note:** Nessus is an example of a scanning tool, not a requirement. A scan report alone does not demonstrate effective vulnerability management.

## Recording audit results

For each sample, record the criterion, evidence reference, sample rationale, result, limitation and any follow-up required. Distinguish a control design gap, an implementation gap and an operating-effectiveness failure. Raise a nonconformity only where the audit evidence supports a failure against an applicable requirement; record observations or improvement opportunities separately.

