# Incident Response & Recovery Policy (IR)
**Version:** 1.0  
**Effective Date:** 2026-06-14  
**Next Review Date:** 2027-06-14  
**Owner:** Chief Technology Officer (CTO)  
**Approved by:** CEO  

## 1. Purpose
To establish a structured incident response capability, including mandatory regulatory reporting timelines for India (CERT-In) and DPDP Act 2023.

## 2. Scope
Applies to all security incidents affecting ApexSaaS production infrastructure, customer data, or core SaaS vendors.

## 3. RACI Matrix
| Activity | GRC Analyst | CTO | Engineering | CEO |
| :--- | :--- | :--- | :--- | :--- |
| Incident Detection | I | **A** | **R** | I |
| Containment & Recovery | I | **A** | **R** | I |
| Regulatory Reporting | **R** | **A** | I | **R** |
| Post-Mortem | **R** | **A** | C | I |

## 4. Policy Clauses
- **P-05.1:** Staff must report suspected security incidents to the CTO within 1 hour of discovery. (Links to R-08, R-09)
- **P-05.2:** The CTO leads containment and eradication via the IR Playbook. The CEO must approve all external communications.
- **P-05.3:** The incident response process must be tested via a documented tabletop exercise at least annually. (Links to R-09)
- **P-05.4:** Regulatory Reporting: Cyber incidents must be reported to CERT-In within **6 hours** of detection. Any personal data breach must be notified to the Data Protection Board of India and affected users without delay (DPDP Act 2023). Core SaaS vendors must be monitored for breach notifications per contractual incident terms. (Links to R-13)

## 5. Day-2 Operational Workflow
1. **Detection:** PagerDuty triggers an alert for anomalous AWS activity.
2. **Triage:** CTO opens a War Room in Slack. Engineering isolates the affected instance.
3. **Regulatory Clock:** GRC Analyst starts the CERT-In 6-hour clock. If PII is confirmed exposed, the DPDP breach notification template is prepared.
4. **Post-Mortem:** Within 5 days, GRC Analyst drafts a Root Cause Analysis (RCA) and opens CAP items for any control failures.
