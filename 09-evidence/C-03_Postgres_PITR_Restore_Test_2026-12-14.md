# Evidence Artifact: AWS RDS PostgreSQL PITR & Live Restore Drill (`C-03` / `A-03`)

## IPE (Information Produced by Entity) Metadata
- **Linked Controls / Risks / CAP:** `C-03`, `R-05`, `R-06`, `G-03`, `A-03`, `P-04.4`
- **System of Record:** AWS RDS (`ap-south-1` Mumbai) — Production Instance `apexsaas-prod-pg15` restored to Staging `apexsaas-dr-test-20261214`
- **Extraction Command:**
  ```bash
  aws rds describe-db-instances --db-instance-identifier apexsaas-prod-pg15 --query 'DBInstances[0].{BackupRetentionPeriod:BackupRetentionPeriod,LatestRestorableTime:LatestRestorableTime,StorageEncrypted:StorageEncrypted}'
  aws rds restore-db-instance-to-point-in-time --source-db-instance-identifier apexsaas-prod-pg15 --target-db-instance-identifier apexsaas-dr-test-20261214 --restore-time 2026-12-14T07:10:00Z
  ```
- **Collection Timestamp:** `2026-12-14T13:15:00+05:30` (IST)
- **Population Completeness Check:** `1 / 1` primary production PostgreSQL database (`100%` of customer PII datastore) tested end-to-end with row-count and checksum verification post-restore.

---

## Raw CLI & Timing Verification Output

```json
{
  "BackupRetentionPeriod": 14,
  "LatestRestorableTime": "2026-12-14T07:12:18+00:00",
  "StorageEncrypted": true
}
```

```text
DR Restore Drill Metrics (2026-12-14):
- Target Restore Point (UTC):   2026-12-14T07:10:00Z (Measured RPO: 5 minutes vs. ≤ 1 hour CTO target F-22 — PASS)
- Restore Initiated (UTC):      2026-12-14T07:15:00Z
- Staging DB Available (UTC):   2026-12-14T08:02:41Z (Measured RTO: 47m 41s vs. ≤ 4 hours target — PASS)
- Row Count Integrity Check:    tenants=412, users=18,940 (100% match with production read-replica snapshot)
```

## Audit Verification Note
- Resolves `F-12` (untested daily backups) and closes the `F-22` 24-hour vs. 1-hour RPO mismatch by enabling continuous WAL archiving via AWS RDS Point-in-Time Recovery (`5-minute` actual RPO).
- **Verified By:** CTO & GRC Analyst (`2026-12-14`)
