# Corrective Action Plan (CAP) Tracker

Every action cites a parent Gap ID (`G-xx`) and Risk ID (`R-xx`). Dates are relative to program start (Day 0).

| Action ID | Action Description | Parent Gap / Risk | Owner | Due | Verification Evidence | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **A-01** | Enforce MFA across the GitHub organization | G-01 / R-01 | CTO | Day 14 | [C-01_GitHub_Org_2FA_Audit_2026-12-14.md](../09-evidence/C-01_GitHub_Org_2FA_Audit_2026-12-14.md) | **Verified** |
| **A-02** | Enforce PAT expiry, least-privilege scoping, and secret scanning | G-06 / R-02 | CTO | Day 30 | [C-06_GitHub_Secret_Scanning_2026-12-14.md](../09-evidence/C-06_GitHub_Secret_Scanning_2026-12-14.md) | **Verified** |
| **A-03** | Enable DB Point-in-Time Recovery (PITR) and execute restore test | G-03 / R-05, R-06 | CTO | Day 45 | [C-03_Postgres_PITR_Restore_Test_2026-12-14.md](../09-evidence/C-03_Postgres_PITR_Restore_Test_2026-12-14.md) | **Verified** |
| **A-04** | Remove 2 ex-contractors; implement offboarding checklist & quarterly reviews | G-04 / R-07 | Head of People, IT Admin | Day 30 | [C-04_Quarterly_Access_Review_2026-12-14.md](../09-evidence/C-04_Quarterly_Access_Review_2026-12-14.md) | **Verified** |
| **A-05** | Build complete asset inventory (cloud + endpoints) with owners | G-02 / R-04 | IT Admin | Day 45 | [C-02_Asset_Inventory_Export_2026-12-14.md](../09-evidence/C-02_Asset_Inventory_Export_2026-12-14.md) | **Verified** |
| **A-06** | Deploy MDM and enforce full-disk encryption on all 50 laptops | G-07 / R-03 | IT Admin | Day 60 | [C-07_MDM_Disk_Encryption_Report_2026-12-14.md](../09-evidence/C-07_MDM_Disk_Encryption_Report_2026-12-14.md) | **Verified** |
| **A-07** | Write Incident Response procedure and run tabletop exercise | G-08 / R-09 | CTO | Day 60 | [C-08_IR_Tabletop_Drill_Report_2026-12-14.md](../09-evidence/C-08_IR_Tabletop_Drill_Report_2026-12-14.md) | **Verified** |
| **A-08** | Reach ≥95% security training completion and run phishing simulation | G-05 / R-08 | Head of People | Day 60 | [C-05_Security_Training_LMS_Report_2026-12-14.md](../09-evidence/C-05_Security_Training_LMS_Report_2026-12-14.md) | **Verified** |
| **A-09** | Publish Data Classification & AUP; restrict customer PII in Slack | G-09 / R-10 | CTO, Head of People | Day 30 | [C-09_Slack_DLP_Retention_Config_2026-12-14.md](../09-evidence/C-09_Slack_DLP_Retention_Config_2026-12-14.md) | **Verified** |
| **A-10** | Add automated cross-tenant isolation tests to CI pipeline | G-10 / R-11 | CTO | Day 45 | [C-10_CI_Tenant_Isolation_Test_2026-12-14.md](../09-evidence/C-10_CI_Tenant_Isolation_Test_2026-12-14.md) | **Verified** |
| **A-11** | Enforce AWS S3 Block Public Access and config drift alerting | G-11 / R-12 | CTO | Day 21 | [C-11_AWS_S3_Public_Access_Block_2026-12-14.md](../09-evidence/C-11_AWS_S3_Public_Access_Block_2026-12-14.md) | **Verified** |
| **A-12** | Complete Vendor Risk Matrix for all 5 core SaaS vendors | G-12 / R-13 | GRC Analyst | Day 30 | [C-12_Vendor_Trust_Center_Audit_2026-12-14.md](../09-evidence/C-12_Vendor_Trust_Center_Audit_2026-12-14.md) | **Verified** |
