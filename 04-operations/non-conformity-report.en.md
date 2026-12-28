[Lire en Français](non-conformity-report_fr.md) | English Version

# Non-Conformity Register

**Illustrative audit period:** Five audit days; actual dates to be agreed with the auditee and recorded in the approved audit programme.
**Lead Auditor:** Lead Auditor (simulation)

> Fictional training scenario. All entities, evidence references and findings are illustrative; this is not a real audit report.

## Finding 1: Major Non-Conformity (MNC)
- **Control:** A.8.2 (Privileged Access Rights)
- **Finding:** Three IT administrators are using their Domain Admin accounts for daily tasks (checking emails, browsing the web) instead of using separate standard accounts.
- **Evidence:** Illustrative evidence reference IAM-LOG-014: sampled authentication events show privileged accounts used for interactive web/email sessions. In a real audit, preserve source, timestamp, sample method and integrity; redact user identifiers and personal data in the report.
- **Risk:** If an admin clicks a phishing link, the entire domain is compromised because the malware inherits Domain Admin privileges.
- **Corrective Action Required:** Provide separate named standard and privileged accounts; prohibit routine email/web use from privileged sessions; enforce just-in-time or time-bound elevation where feasible; restrict privileged access to approved hardened administration workstations; review group membership and monitor privileged activity. Validate effectiveness through a subsequent sample.

## Finding 2: Minor Non-Conformity (mNC)
- **Control:** A.8.15 (Logging)
- **Finding:** The firewall platform retains searchable logs for 30 days, while the organisation's approved Logging and Monitoring Standard requires 12 months for this log category. The retention mismatch is an internal-policy nonconformity in this scenario; DORA does not establish a universal one-year retention period for all ICT logs.
- **Evidence:** Firewall configuration screenshot shows a 30-day retention setting.
- **Risk:** Reduced ability to investigate incidents over the organisation's defined look-back period. Assess the actual business, legal, regulatory and forensic need for this log category, including storage integrity, access restrictions and deletion controls.
- **Corrective Action Required:** Reconcile the retention standard with the documented risk assessment and applicable obligations; implement approved retention in the firewall or central log platform; test retrieval, integrity protection and authorised deletion. SIEM forwarding alone does not prove retention.

## Finding 3: Opportunity for Improvement (OFI)
- **Control:** A.7.4 (Physical Security Monitoring)
- **Finding:** The CCTV system retains footage for seven days. The audit has not established a universal 30-day requirement; assess whether this period is sufficient against the site's threat model, incident-detection latency, privacy rules and documented retention schedule.
- **Evidence:** Interview with the Facilities Manager.
- **Risk:** If a physical intrusion occurs, relevant footage may be overwritten before an investigation begins.
- **Corrective Action Required:** Determine and document a proportionate retention period based on the site's threat model, incident-detection and investigation timelines, applicable privacy and legal requirements, and approved retention schedule. Adjust NVR capacity only where the documented assessment justifies it.


