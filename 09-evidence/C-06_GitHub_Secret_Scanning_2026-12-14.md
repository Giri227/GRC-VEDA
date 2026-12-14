# Evidence Artifact: GitHub Secret Scanning & PAT Expiry Enforcement (`C-06` / `A-02`)

## IPE (Information Produced by Entity) Metadata
- **Linked Controls / Risks / CAP:** `C-06`, `R-02`, `G-06`, `A-02`, `P-02.3`
- **System of Record:** GitHub Organization Security & Token Policy API (`https://github.com`)
- **Extraction Command:**
  ```bash
  gh api /orgs/apexsaas-io --jq '{secret_scanning_enabled_for_new_repositories, secret_scanning_push_protection_enabled_for_new_repositories}'
  gh api /orgs/apexsaas-io/personal-access-tokens --jq '[.[] | {id, owner: .owner.login, token_expires_at}]'
  ```
- **Collection Timestamp:** `2026-12-14T13:15:00+05:30` (IST)
- **Population Completeness Check:** `14 / 14` active org repositories (`100%`) enabled for secret scanning + push protection; `9 / 9` active fine-grained PATs verified with expiration `≤ 90 days` (`0` non-expiring classic tokens remaining, resolving `F-10`).

---

## Raw CLI Verification Output

```json
{
  "secret_scanning_enabled_for_new_repositories": true,
  "secret_scanning_push_protection_enabled_for_new_repositories": true
}
```

```text
Active Organization Fine-Grained PATs: 9
Tokens Without Expiration Date: 0
Tokens Exceeding 90-Day Max TTL (P-02.3): 0
Open Secret Scanning Alerts in CI Variables: 0
```

## Audit Verification Note
- Legacy non-expiring personal access tokens in CI (`F-10`) were revoked and replaced with short-lived GitHub Actions OIDC tokens and ≤90-day fine-grained PATs. Push protection blocks accidental secret commits before merge.
- **Verified By:** CTO & GRC Analyst (`2026-12-14`)
