[🇫🇷 Lire en Français](audit-checklist_fr.md) | 🇬🇧 English Version

# ISO 27001:2022 Audit Checklist

**Instructions for the Auditor:** For each control, ask the process owner for evidence. Do not accept verbal assurances without documentation.

## Clause 6: Planning (Risk Management)
- [ ] **6.1.2 Risk Assessment:** Has the organization defined a risk assessment methodology? (Check: EBIOS RM methodology document).
- [ ] **6.1.3 Risk Treatment:** Is there a Statement of Applicability (SoA)? Does it justify why certain controls were excluded? (Check: SoA document).
- [ ] **Evidence required:** Risk register approved by management within the last 12 months.

## A.5.15: Access Control
- [ ] **Policy:** Is there an approved Access Control Policy?
- [ ] **Least Privilege:** Are user access rights reviewed periodically? (Check: Last quarterly access review report).
- [ ] **Evidence required:** Active Directory export showing users and their assigned groups.
- **Test:** Ask the HR Director if a recently departed employee still has access. (Simulated).

## A.8.2: Privileged Access Rights
- [ ] **Restriction:** Is the use of administrative privileges restricted and controlled?
- [ ] **Segregation:** Are admin accounts separate from standard user accounts for daily tasks?
- [ ] **Evidence required:** List of all Domain Admins and the justification for each.

## A.8.15: Logging
- [ ] **Event Logs:** Are event logs produced and retained? (Check: SIEM dashboard).
- [ ] **Protection:** Are logs protected against tampering? (Check: Are logs sent to an immutable storage or a separate log management system?).
- [ ] **Evidence required:** Configuration screenshot of the logging system (e.g., Wazuh/ELK).

## A.8.8: Management of Technical Vulnerabilities
- [ ] **Timely Patching:** Is there a process to identify and patch vulnerabilities in a timely manner? (Check: Vulnerability management policy).
- [ ] **Evidence required:** A recent vulnerability scan report (e.g., Nessus) and the remediation tickets created from it.

