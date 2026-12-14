# Risk Register

Every risk is structured as **Cause → Event → Impact**, cites at least one Fact ID (`F-xx`), and names a Control (`C-xx`) and Action (`A-xx`) for any residual target.

## Risk Appetite & Escalation Thresholds

ApexSaaS operates with a **low risk appetite** for customer data exposure (`DPDP Act 2023`) and production availability, and a **moderate risk appetite** for internal operational tooling during pre-SOC 2 readiness.

| Score Band | Severity | Appetite Status | Required Treatment & Escalation Authority | Maximum Remediation SLA |
| :--- | :--- | :--- | :--- | :--- |
| **1 – 4** | **Low** | Within Appetite | Accept or monitor via standard controls; IT Admin / Team Lead sign-off | Next scheduled cycle |
| **5 – 9** | **Medium** | Conditional | Mitigate via CAP or document a 90-day Risk Acceptance Memo approved by **CTO** | 60 days |
| **10 – 16** | **High** | Outside Appetite | Mandatory Corrective Action Plan (`CAP`) tracked weekly; **CTO** accountable | 30 days |
| **20 – 25** | **Critical** | Unacceptable | Immediate production change freeze and emergency containment; **CEO & CTO** sign-off | 7 days (or 24h containment) |

| Risk ID | Fact ID(s) | Cause → Event → Impact | L × I = Inherent | Named Control | Action | Target Residual (L × I) | Rationale (Why) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **R-01** | F-09 | Optional GitHub MFA (~30% unprotected) → Credential stuffing or phished password leads to GitHub account takeover → Exposes proprietary source code and CI secrets. | 4 × 4 = 16 (H) | **C-01** (MFA) | **A-01** | 2 × 4 = 8 (M) | Enforcing MFA cuts takeover likelihood from 4 to 2; impact remains 4 if breached. |
| **R-02** | F-10, F-05 | Non-expiring PATs stored in CI variables → Leaked token enables unauthorized repository write/code tampering → Supply-chain compromise of customer-facing app. | 3 × 5 = 15 (H) | **C-06** (Token & Secret Hygiene) | **A-02** | 2 × 5 = 10 (H) | Expiry and secret scanning reduce likelihood (3→2), but impact of code tampering remains 5. |
| **R-03** | F-07, F-16 | No MDM and unencrypted laptop disks → Lost or stolen laptop exposes local customer data/cached credentials → Unauthorized data disclosure. | 3 × 4 = 12 (H) | **C-07** (Endpoint & Disk Encryption) | **A-06** | 2 × 3 = 6 (M) | Full-disk encryption + remote wipe reduces both likelihood of readable exposure (3→2) and impact (4→3). |
| **R-04** | F-11 | Outdated, laptop-only asset inventory (8 months old) → Unmanaged cloud asset or shadow service goes unpatched → Breach via forgotten endpoint. | 3 × 3 = 9 (M) | **C-02** (Asset Inventory) | **A-05** | 2 × 3 = 6 (M) | Complete inventory with owners lowers likelihood of unmonitored assets (3→2). |
| **R-05** | F-12 | Daily DB backups exist but restore has never been tested → Backup corruption or misconfiguration causes restore failure → Prolonged outage and permanent data loss. | 3 × 5 = 15 (H) | **C-03** (Backups & Restore) | **A-03** | 2 × 4 = 8 (M) | Tested restores cut failure likelihood (3→2) and bound outage impact (5→4). |
| **R-06** | F-12, F-22 | Daily backup schedule vs. 1-hour CTO RPO target → Outage between daily snapshots loses up to 24 hours of customer project data → Breaches RPO and customer trust. | 3 × 4 = 12 (H) | **C-03** (Backups & Restore) | **A-03** | 2 × 3 = 6 (M) | Point-in-time recovery (PITR) aligns actual RPO to 1 hour, reducing likelihood and impact. |
| **R-07** | F-13 | Email-based offboarding and no access reviews (2 ex-contractors retain GitHub) → Former contractor accesses or exfiltrates code/data → Insider breach. | 4 × 4 = 16 (H) | **C-04** (Access Reviews & Offboarding) | **A-04** | 2 × 4 = 8 (M) | Formal checklist + quarterly reviews cut likelihood (4→2); impact remains 4. |
| **R-08** | F-14 | 60% training completion and no phishing tests → Staff fall for targeted phishing → Credential compromise across Google/Slack/AWS. | 4 × 3 = 12 (H) | **C-05** (Security Awareness) | **A-08** | 3 × 3 = 9 (M) | 95% training + phishing sims reduce click likelihood (4→3); human error remains non-zero. |
| **R-09** | F-15 | No written incident response process → Ad-hoc, slow, inconsistent handling during a breach → Extended downtime and missed customer/regulator notifications. | 3 × 4 = 12 (H) | **C-08** (Incident Management) | **A-07** | 2 × 3 = 6 (M) | Documented playbook + tabletop exercise cut response delay likelihood (3→2) and impact (4→3). |
| **R-10** | F-04 | Staff paste customer names and screenshots into Slack → Slack account compromise or misconfiguration exposes customer PII/project data → Confidentiality breach. | 3 × 3 = 9 (M) | **C-09** (Data Handling & DLP) | **A-09** | 2 × 3 = 6 (M) | Acceptable Use + Data Classification policy & retention rules reduce likelihood (3→2). |
| **R-11** | F-06, F-18 | Multi-tenant app on shared AWS DB → Logic bug bypasses tenant isolation → Cross-tenant data leakage (critical confidentiality failure). | 2 × 5 = 10 (H) | **C-10** (Tenant Isolation Testing) | **A-10** | 1 × 5 = 5 (M) | Automated tenant-isolation tests in CI (building on PR review `F-18`) cut likelihood (2→1). |
| **R-12** | F-06 | Customer uploads stored in AWS S3 bucket → Misconfigured bucket ACL/policy makes bucket public → Mass exposure of customer files. | 2 × 5 = 10 (H) | **C-11** (Cloud Storage Security) | **A-11** | 1 × 5 = 5 (M) | Enforcing S3 Block Public Access + config checks cuts likelihood (2→1). |
| **R-13** | F-20 | Reliance on 5 SaaS vendors (Notion, Slack, Zoom, Dropbox, GitHub) → Key vendor outage or breach → Operational disruption or third-party data exposure. | 3 × 3 = 9 (M) | **C-12** (Vendor Risk Management) | **A-12** | 2 × 3 = 6 (M) | Annual vendor review + contractual incident terms reduce likelihood of unmitigated exposure (3→2). |
