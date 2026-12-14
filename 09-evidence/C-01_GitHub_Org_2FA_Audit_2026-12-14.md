# Evidence Artifact: GitHub Organization 2FA Enforcement (`C-01` / `A-01`)

## IPE (Information Produced by Entity) Metadata
- **Linked Controls / Risks / CAP:** `C-01`, `R-01`, `G-01`, `A-01`, `P-02.1`, `P-03.1`
- **System of Record:** GitHub Organization Security Settings (`https://github.com`)
- **Extraction Command:**
  ```bash
  gh api /orgs/apexsaas-io --jq '{login, two_factor_requirement_enabled, members_can_create_public_repositories}'
  gh api /orgs/apexsaas-io/members --jq 'length'
  gh api /orgs/apexsaas-io/members?filter=2fa_disabled --jq 'length'
  ```
- **Collection Timestamp:** `2026-12-14T12:55:00+05:30` (IST)
- **Population Completeness Check:** `22 / 22` engineering & DevOps GitHub members (`100%` of technical staff) reconciled against HR active roster; `0` members with `2fa_disabled`.

---

## Raw CLI Verification Output

```json
{
  "login": "apexsaas-io",
  "two_factor_requirement_enabled": true,
  "members_can_create_public_repositories": false
}
```

```text
Total Active Org Members: 22
Members with 2FA Disabled: 0
```

## Audit Verification Note
- Organization-wide two-factor authentication (`two_factor_requirement_enabled: true`) is actively enforced, resolving `F-09` (where 30% of developers previously lacked 2FA).
- **Verified By:** CTO & GRC Analyst (`2026-12-14`)
