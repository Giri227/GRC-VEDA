# Authentication & Credential Policy (AUTH)
**Version:** 1.0  
**Effective Date:** 2026-06-14  
**Next Review Date:** 2027-06-14  
**Owner:** Chief Technology Officer (CTO)  
**Approved by:** CEO  

## 1. Purpose
To establish strict authentication requirements to prevent unauthorized access to ApexSaaS infrastructure and customer data.

## 2. Scope
Applies to all corporate accounts (Google Workspace), source code repositories (GitHub), and cloud infrastructure (AWS).

## 3. RACI Matrix
| Activity | GRC Analyst | CTO | IT Admin | Developers |
| :--- | :--- | :--- | :--- | :--- |
| Policy Definition | **R** | **A** | C | I |
| MFA Enforcement | I | **A** | **R** | **R** |
| PAT Rotation | I | **A** | I | **R** |

## 4. Policy Clauses
- **P-02.1:** MFA is mandatory for all staff and contractors on Google, GitHub, AWS, and SaaS tools. (Links to R-01)
- **P-02.2:** Where supported, tools must authenticate via Google Workspace SSO to centralize access control. (Links to R-07)
- **P-02.3:** GitHub Personal Access Tokens (PATs) must expire in ≤90 days, use least privilege, and never sit in code or plaintext CI variables. (Links to R-02)
- **P-02.4:** Company laptops must enforce full-disk encryption (FileVault/BitLocker) and a 5-minute screen lock timeout. (Links to R-03)

## 5. Day-2 Operational Workflow
1. **MFA Enforcement:** CTO enables "Require 2FA" at the GitHub Organization level (A-01). Non-compliant users are automatically removed.
2. **PAT Rotation:** Developers must use GitHub's fine-grained PATs with mandatory expiration. Secret scanning is enabled.
3. **Exception Process:** Legacy systems that do not support MFA must be isolated in a separate network segment with a documented Risk Acceptance Memo expiring in 90 days.
