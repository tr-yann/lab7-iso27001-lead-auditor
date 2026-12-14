[🇫🇷 Lire en Français](soc2-trust-services-mapping_fr.md) | 🇬🇧 English Version

# SOC 2 Trust Services Criteria vs ISO 27001 Mapping

## Purpose
This document maps ISO/IEC 27001:2022 Annex A controls to the SOC 2 Trust Services Criteria (TSC) to support customer assurance, audit readiness and evidence reuse.

## SOC 2 TSC Categories
- Security (Common Criteria)
- Availability
- Processing Integrity
- Confidentiality
- Privacy

## Mapping Highlights

| SOC 2 TSC | ISO 27001:2022 Annex A | Evidence examples |
|---|---|---|
| CC6 Logical and physical access | A.5.15, A.8.2, A.8.3, A.8.5 | Access reviews, IAM exports, MFA enforcement, privileged access logs |
| CC7 System operations | A.8.15, A.8.16, A.8.8 | SIEM dashboards, vulnerability scans, patch SLAs, incident tickets |
| CC8 Change management | A.8.25, A.8.32 | Change tickets, pull-request approvals, CI/CD logs |
| CC9 Risk mitigation | A.5.7, A.8.8, A.5.19 | Risk register, vendor assessments, remediation plans |
| A1 Availability | A.5.29, A.5.30, A.8.13, A.8.14 | BCP/DRP, backup restore tests, RTO/RPO evidence |
| C1 Confidentiality | A.8.12, A.8.24 | Encryption configs, DLP rules, data classification |
| P1 Privacy | A.5.34, A.8.11 | Privacy notices, DPIA, retention schedules |

## Evidence Management
- Maintain a control-evidence matrix: control ID, evidence type, owner, frequency, repository.
- Keep point-in-time and period evidence separated.
- Use ISO 27001 internal audit evidence as a foundation; adapt to SOC 2 report period and auditor sampling.

## SOC 2 Report Types
- Type I: design at a point in time.
- Type II: design and operating effectiveness over a period.

## Customer Assurance Use
- Use this mapping to answer customer security questionnaires and due diligence requests.
- Provide control descriptions, evidence summaries and remediation status; do not disclose sensitive raw logs unless required under NDA.
