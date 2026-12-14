# Data Handling & Cloud Security Policy (DATA)
**Version:** 1.0  
**Effective Date:** 2026-06-14  
**Next Review Date:** 2027-06-14  
**Owner:** Chief Technology Officer (CTO)  
**Approved by:** CEO  

## 1. Purpose
To define data classification, encryption standards, and cloud configuration requirements to comply with DPDP Act 2023 and SOC 2 Confidentiality criteria.

## 2. Scope
Applies to all customer data stored in AWS RDS (PostgreSQL) and AWS S3, as well as internal data in Google Workspace.

## 3. RACI Matrix
| Activity | GRC Analyst | CTO | Engineering | IT Admin |
| :--- | :--- | :--- | :--- | :--- |
| Data Classification | **R** | **A** | C | I |
| S3 Configuration | I | **A** | **R** | I |
| Backup & Restore | I | **A** | **R** | I |

## 4. Policy Clauses
- **P-04.1:** Data must be classified as Public, Internal, or Confidential. Customer PII is strictly Confidential (DPDP Sec. 8(5)). (Links to R-10, R-12)
- **P-04.2:** Confidential data in AWS RDS/S3 and on laptops must be encrypted at rest. S3 Account-level "Block Public Access" must be enabled. (Links to R-03, R-12)
- **P-04.3:** App changes touching multi-tenant queries must pass automated tenant-isolation tests in CI to prevent cross-tenant data leakage. (Links to R-11)
- **P-04.4:** Production databases must use Point-In-Time Recovery (PITR) for a 1-hour RPO, with restore tests executed and logged quarterly. (Links to R-05, R-06)

## 5. Day-2 Operational Workflow
1. **Data Handling:** Slack DLP rules block credit card numbers and DPDP-protected PII in public channels.
2. **Cloud Config:** AWS Config rules automatically remediate any S3 bucket that becomes public (A-11).
3. **Backup Testing:** Engineering runs a quarterly cron job that restores the prod DB to a staging environment, measures the time, and logs it in `09-evidence/`.
