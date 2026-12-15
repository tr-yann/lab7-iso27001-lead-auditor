[Lire en Français](non-conformity-report_fr.md) | English Version

# Non-Conformity Register

**Audit Date:** December 15-19, 2026
**Lead Auditor:** Lead Auditor (simulation)

> Fictional training scenario. All entities, evidence references and findings are illustrative; this is not a real audit report.

## Finding 1: Major Non-Conformity (MNC)
- **Control:** A.8.2 (Privileged Access Rights)
- **Finding:** Three IT administrators are using their Domain Admin accounts for daily tasks (checking emails, browsing the web) instead of using separate standard accounts.
- **Evidence:** Active Directory audit logs show Domain Admin accounts logging into public websites and personal email.
- **Risk:** If an admin clicks a phishing link, the entire domain is compromised because the malware inherits Domain Admin privileges.
- **Corrective Action Required:** Immediately create standard user accounts for the three admins and restrict Domain Admin accounts to server console access only.

## Finding 2: Minor Non-Conformity (mNC)
- **Control:** A.8.15 (Logging)
- **Finding:** The firewall logs are retained for only 30 days, but the Access Control Policy states that logs must be kept for 1 year (to align with DORA requirements).
- **Evidence:** Firewall configuration screenshot shows a 30-day retention setting.
- **Risk:** Inability to investigate incidents that occurred more than 30 days ago, leading to potential regulatory fines.
- **Corrective Action Required:** Update firewall configuration to retain logs for 1 year, or integrate the firewall with the central SIEM.

## Finding 3: Opportunity for Improvement (OFI)
- **Control:** A.7.4 (Physical Security Monitoring)
- **Finding:** The CCTV cameras at the datacenter entrance are functional, but the footage is only kept for 7 days. Industry best practice suggests 30 days.
- **Evidence:** Interview with the Facilities Manager.
- **Risk:** If a physical breach occurs, the evidence might be overwritten before the investigation begins.
- **Corrective Action Required:** Consider upgrading the NVR storage to allow for 30-day retention.


