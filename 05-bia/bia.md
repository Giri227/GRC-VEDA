# Business Impact Analysis (BIA)

Scope: `F-21` (AWS production, GitHub, Slack, Google Workspace). Target thresholds set by CTO (`F-22`): **RTO ≤ 4 hours**, **RPO ≤ 1 hour**.

| System / Process | Business Impact of Outage | Max Tolerable Downtime (MTD) | Target RTO | Target RPO | Actual Backup / Recovery | Finding & Action |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **AWS Production** (`F-06`, `F-21`) | Customer-facing SaaS down; SLA & SOC 2 trust impact (`F-01`) | 4 hours | 4 hours (`F-22`) | 1 hour (`F-22`) | Daily DB snapshots (`F-12`), **never tested** | **CRITICAL GAP (`G-03`)**: Daily backups risk ~24h data loss vs. 1h RPO. **Action: `A-03`** (Enable PITR & test restore). |
| **GitHub** (`F-05`, `F-21`) | Engineering cannot deploy fixes or hotfixes | 24 hours | 8 hours | 1 hour (distributed git) | Git distributed clones; CI config in repo | Low data-loss risk, but account takeover/token leak (`R-01`, `R-02`) addressed by `A-01`, `A-02`. |
| **Google Workspace** (`F-03`, `F-21`) | Email, docs, and SSO disrupted across 50 staff | 8 hours | 4 hours | 1 hour (SaaS) | Google cloud redundancy | Single point of failure for SSO (`F-03`); monitor status. |
| **Slack** (`F-04`, `F-21`) | Internal comms & incident coordination slowed | 12 hours | 8 hours | 4 hours (SaaS) | Slack cloud redundancy | Fallback to Google Meet/email during outage; restrict PII (`A-09`). |
