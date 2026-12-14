# Access Control Policy (ACC)
**Version:** 1.0  
**Effective Date:** 2026-06-14  
**Next Review Date:** 2027-06-14  
**Owner:** Chief Technology Officer (CTO)  
**Approved by:** CEO  

## 1. Purpose
To ensure least-privilege access to systems and enforce strict offboarding procedures to prevent unauthorized access.

## 2. Scope
Applies to AWS Production, GitHub organization, Google Workspace, and Slack.

## 3. RACI Matrix
| Activity | GRC Analyst | CTO | IT Admin | Head of People |
| :--- | :--- | :--- | :--- | :--- |
| Policy Definition | **R** | **A** | C | I |
| Quarterly Access Reviews| **R** | **A** | C | I |
| Offboarding Execution | I | **A** | **R** | **R** |

## 4. Policy Clauses
- **P-03.1:** Access to AWS production, GitHub, and customer data is strictly least-privilege and role-based. (Links to R-01, R-11)
- **P-03.2:** HR triggers an offboarding checklist; IT must revoke all Google, GitHub, AWS, and Slack access within 4 hours of termination. (Links to R-07)
- **P-03.3:** The CTO and IT Admin must conduct and sign off on quarterly access reviews to ensure no stale or excessive permissions exist. (Links to R-07)
- **P-03.4:** Every cloud resource, repository, and endpoint must be recorded in the asset inventory with an assigned owner. (Links to R-04)

## 5. Day-2 Operational Workflow
1. **Onboarding:** HR submits access request; CTO approves role-based groups in Google Workspace.
2. **Offboarding:** HR marks employee as terminated in the HRIS. This triggers a PagerDuty alert to IT. IT runs a script to revoke GitHub/AWS/Google access and logs the timestamp.
3. **Quarterly Review:** CTO exports the AWS IAM and GitHub member list, cross-references with HR, and signs the Access Review Log.

## 6. Segregation of Duties (SoD) Matrix

To prevent unauthorized production changes and self-approval of privileges across our 50-person engineering team, incompatible duties are strictly separated across roles:

| Workflow Stage | Developer | Peer Engineer | CI/CD Pipeline | CTO | IT Admin / GRC |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Write Application / Infra Code** | **Execute** | — | — | — | — |
| **Approve Pull Request (`F-18`)** | Prohibited | **Approve** | — | Approve (fallback) | — |
| **Deploy to Production (`F-19`)** | Prohibited | Prohibited | **Execute (Automated)** | Emergency Break-Glass | — |
| **Grant / Revoke Production IAM (`P-03.1`)** | Prohibited | Prohibited | — | **Approve** | **Execute (`IT Admin`)** |
| **Quarterly Access Review Sign-Off (`P-03.3`)** | Prohibited | Prohibited | — | **Approve** | **Audit (`GRC`)** |
