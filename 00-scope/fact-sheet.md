# ApexSaaS Fact Sheet

Every company fact used in this GRC capstone is invented and defined once here. All other documents must cite these IDs (`F-01` through `F-22`).

| ID | Fact |
| :--- | :--- |
| **F-01** | The largest customer wants a SOC 2 report within 12 months. |
| **F-02** | Data held: names, work emails, project content, billing contacts; card data stays with an external processor. |
| **F-03** | Google Workspace is used for email, documents, and single sign-on (SSO) for some tools. |
| **F-04** | Staff paste customer names and screenshots into Slack. |
| **F-05** | GitHub holds the code and CI; secrets are sometimes in repository variables. |
| **F-06** | AWS (Mumbai) runs the app servers and a managed database; one bucket holds customer uploads. |
| **F-07** | Laptops (50 total: 80% macOS, 20% Windows) have no central device management (MDM). |
| **F-08** | Staff reach production through the cloud console and a bastion host. |
| **F-09** | MFA is enforced on Google Workspace but optional on GitHub; about 30% of developers have not enabled it. |
| **F-10** | Personal access tokens (PATs) never expire and some sit in CI variables. |
| **F-11** | The asset inventory covers laptops only and is eight months old. |
| **F-12** | Daily database backups exist, but a restore has never been tested. |
| **F-13** | No scheduled access reviews; offboarding is an email; two ex-contractors keep GitHub access. |
| **F-14** | Security training completion is 60%; no phishing tests are conducted. |
| **F-15** | There is no written incident response process. |
| **F-16** | Database and bucket encryption is on; laptop disk encryption is not enforced. |
| **F-17** | Existing strength: 90-day AWS audit logging is enabled. |
| **F-18** | Existing strength: Pull-request review is required before merging code. |
| **F-19** | Existing strength: Separate production and development AWS accounts exist. |
| **F-20** | Vendors to assess: Notion, Slack, Zoom, Dropbox, GitHub. |
| **F-21** | Systems in scope for Business Impact Analysis (BIA): AWS production, GitHub, Slack, Google Workspace. |
| **F-22** | The CTO wants production back within 4 hours (RTO) and no more than 1 hour of data lost (RPO). |

## Compliance Obligations & Regulatory Calendar

| Obligation / Framework | Governing Clause / Mandate | Core Requirement for ApexSaaS | Mandatory SLA / Cadence | Owner |
| :--- | :--- | :--- | :--- | :--- |
| **CERT-In Cyber Security Directions (2022)** | Mandatory Incident Reporting & Log Retention | Report cyber incidents (data leaks, unauthorized access, DDoS) to CERT-In; retain ICT system logs (`F-17`) | **Report within 6 hours** of detection; **180-day** log retention | CTO & GRC Analyst |
| **India DPDP Act (2023)** | Section 8(5) & Section 8(6) | Implement reasonable technical/organizational security safeguards for customer PII; notify Data Protection Board & affected users on personal data breach | **Continuous** safeguards; breach notice **without delay** | CTO & CEO |
| **SOC 2 Type II Readiness (`F-01`)** | Trust Services Criteria (`CC1`–`CC9`, `A1`, `C1`) | Demonstrate 3–6 months of uninterrupted **Operating Effectiveness** across `C-01` through `C-12` prior to audit window | **12-month** customer deadline (`F-01`) | GRC Analyst & CTO |
| **Access & Privilege Governance (`P-03.3`)** | ISO 27001:2022 `A.5.18` / SOC 2 `CC6.3` | Reconcile GitHub, AWS IAM, Google Workspace, and Slack users against HR active roster (`A-04`) | **Quarterly** (and within **4 hours** of termination) | IT Admin & CTO |
| **Database Disaster Recovery (`P-04.4`)** | ISO 27001:2022 `A.8.13` / SOC 2 `A1.2` | Execute live staging restore from AWS RDS Point-in-Time Recovery (`A-03`) to verify `RTO ≤ 4h` and `RPO ≤ 1h` (`F-22`) | **Quarterly** | CTO & Engineering |
| **Third-Party Vendor Due Diligence (`P-01.4`)** | ISO 27001:2022 `A.5.21` / SOC 2 `CC9.2` | Review public Trust Center attestations (SOC 2 / ISO 27001), MFA support, and data residency for core vendors (`A-12`) | **Annually** (and prior to new vendor onboarding) | GRC Analyst |
