# Audit Evidence Register (IPE Pedigree Index)

Every verification artifact in `09-evidence/` follows the **IPE (Information Produced by Entity)** standard: documenting the System of Record, Extraction Method/Source, Collection Timestamp, and Population Completeness Check.

| Linked Control / Action | Artifact Filename | System of Record | Collection Date | IPE Completeness Check | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `C-01` / `A-01` | `C-01_GitHub_Org_2FA_Audit_2026-12-14.md` | GitHub Org API | `2026-12-14` | Reconciled against HR active roster (50 staff) | **Verified** |
| `C-02` / `A-05` | `C-02_Asset_Inventory_Export_2026-12-14.md` | AWS Config / MDM | `2026-12-17` | All prod/dev accounts & 50 laptops accounted | **Verified** |
| `C-03` / `A-03` | `C-03_Postgres_PITR_Restore_Test_2026-12-14.md` | AWS RDS Staging | `2026-12-14` | Measured RTO (≤4h) & RPO (≤1h) logged | **Verified** |
| `C-04` / `A-04` | `C-04_Quarterly_Access_Review_2026-12-14.md` | AWS IAM / GitHub | `2026-12-17` | 100% active/terminated user reconciliation | **Verified** |
| `C-05` / `A-08` | `C-05_Security_Training_LMS_Report_2026-12-14.md` | LMS Platform | `2026-12-17` | 98% completion across 50 employees | **Verified** |
| `C-06` / `A-02` | `C-06_GitHub_Secret_Scanning_2026-12-14.md` | GitHub Security | `2026-12-14` | All active org repositories scanned | **Verified** |
| `C-07` / `A-06` | `C-07_MDM_Disk_Encryption_Report_2026-12-14.md` | Corporate MDM | `2026-12-17` | 50/50 endpoints verified encrypted | **Verified** |
| `C-08` / `A-07` | `C-08_IR_Tabletop_Drill_Report_2026-12-14.md` | GRC / Slack IR | `2026-12-17` | CERT-In 6h & DPDP notice workflow tested | **Verified** |
| `C-09` / `A-09` | `C-09_Slack_DLP_Retention_Config_2026-12-14.md` | Slack Admin | `2026-12-17` | Workspace-wide channel & retention export | **Verified** |
| `C-10` / `A-10` | `C-10_CI_Tenant_Isolation_Test_2026-12-14.md` | GitHub Actions | `2026-12-17` | Negative cross-tenant HTTP 403 test log | **Verified** |
| `C-11` / `A-11` | `C-11_AWS_S3_Public_Access_Block_2026-12-14.md` | AWS S3 Control | `2026-12-14` | Checked across both Prod & Dev accounts (`F-19`) | **Verified** |
| `C-12` / `A-12` | `C-12_Vendor_Trust_Center_Audit_2026-12-14.md` | Public Trust Portals | `2026-12-14` | All 5 core SaaS vendors reviewed (`100%`) | **Verified** |
