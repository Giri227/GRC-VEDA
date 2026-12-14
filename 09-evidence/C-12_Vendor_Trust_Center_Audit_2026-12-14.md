# Evidence Artifact: Core SaaS Vendor Trust Center Audit (`C-12` / `A-12`)

## IPE (Information Produced by Entity) Metadata
- **Linked Controls / Risks / CAP:** `C-12`, `R-13`, `G-12`, `A-12`, `P-01.4`, `P-05.4`
- **System of Record:** Vendor Public Trust Centers & Security Compliance Portals
- **Collection Method:** Manual inspection of live public trust disclosures, compliance attestations, and data residency documentation
- **Collection Timestamp:** `2026-12-14T12:45:00+05:30` (IST)
- **Population Completeness Check:** `5 / 5` core SaaS vendors (`100%`) from `fact-sheet.md` (`F-20`) reviewed

---

## Vendor Due Diligence Matrix

| Vendor | Service Scope | Verified Public Attestations | Auth / SSO Support | Data Residency | Review Finding & Residual Risk Note |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Amazon Web Services (AWS)** | Cloud hosting, RDS PostgreSQL, S3 (`F-19`) | SOC 1/2/3 Type II, ISO 27001:2022, ISO 27017/27018, PCI DSS | IAM Identity Center SAML SSO + Hardware/Virtual MFA | `ap-south-1` (Mumbai) configured for DPDP data localization | Attestation claimed on public trust center (`https://amazon.com`) as of Dec 2026. Full SOC 2 report downloadable via AWS Artifact under NDA. |
| **GitHub** | Source code, CI/CD Actions, Secret Scanning | SOC 2 Type II, ISO 27001:2022 | Organization-enforced 2FA + SAML SSO | US / Global cloud | Attestation claimed on public trust center (`https://github.com`) as of Dec 2026. No customer PII stored in repos (`P-04.1`). |
| **Google Workspace** | Corporate email, Drive, Primary Identity Provider | SOC 2/3, ISO 27001:2022, ISO 27017/27018 | Native Google 2-Step Verification (Primary IdP for `P-02.2`) | `asia-south1` (Mumbai) data region policy available | Attestation claimed on public trust center (`https://google.com`) as of Dec 2026. |
| **Slack** | Internal engineering & ops messaging (`F-04`) | SOC 2 Type II, SOC 3, ISO 27001:2022, ISO 27017/27018 | Google Workspace SAML SSO (Business+/Enterprise) / Workspace 2FA | US default (India residency on Enterprise Grid) | Attestation claimed on public trust center (`https://slack.com`) as of Dec 2026. Mitigated via `P-01.2` strict ban on customer PII in channels. |
| **Zoom** | External customer calls & internal meetings | SOC 2 Type II, ISO 27001:2022 | Google SSO + native 2FA enforced | Global routing with regional controls | Attestation claimed on public trust center (`explore.zoom.us/en/trust/`) as of Dec 2026. Cloud recording of customer PII restricted. |

---

## Sign-Off
- **Reviewed By:** GRC Analyst
- **Review Date:** `2026-12-14`
- **Next Scheduled Annual Review:** `2027-12-14` (`P-01.4`)
