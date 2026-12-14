# Evidence Artifact: AWS S3 Account-Level Block Public Access (`C-11` / `A-11`)

## IPE (Information Produced by Entity) Metadata
- **Linked Controls / Risks / CAP:** `C-11`, `R-12`, `G-11`, `A-11`, `P-04.1`, `P-04.2`
- **System of Record:** AWS S3 Control API (`ap-south-1` Mumbai) across Prod (`111122223333`) and Dev (`444455556666`) accounts (`F-19`)
- **Extraction Command:**
  ```bash
  aws s3control get-public-access-block --account-id 111122223333
  aws s3control get-public-access-block --account-id 444455556666
  ```
- **Collection Timestamp:** `2026-12-14T12:55:00+05:30` (IST)
- **Population Completeness Check:** `2 / 2` AWS accounts (`100%` of ApexSaaS AWS footprint) checked; all four S3 public access block flags return `true`.

---

## Raw CLI Verification Output

### Production Account (`111122223333` — `ap-south-1`)
```json
{
  "PublicAccessBlockConfiguration": {
    "BlockPublicAcls": true,
    "IgnorePublicAcls": true,
    "BlockPublicPolicy": true,
    "RestrictPublicBuckets": true
  }
}
```

### Development Account (`444455556666` — `ap-south-1`)
```json
{
  "PublicAccessBlockConfiguration": {
    "BlockPublicAcls": true,
    "IgnorePublicAcls": true,
    "BlockPublicPolicy": true,
    "RestrictPublicBuckets": true
  }
}
```

## Audit Verification Note
- Account-level S3 Block Public Access is enforced across both Prod and Dev accounts, preventing accidental bucket exposure of confidential customer data (`DPDP Act 2023 Sec. 8(5)`).
- **Verified By:** CTO & GRC Analyst (`2026-12-14`)
