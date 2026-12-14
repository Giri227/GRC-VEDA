# Executive Summary: ApexSaaS 60-Day Security & SOC 2 Readiness Plan

## Why We Are Doing This
ApexSaaS's largest customer requires a SOC 2 report within 12 months (`F-01`). Right now, our 50-person team has strong engineering foundations—90-day AWS audit logging (`F-17`), mandatory pull-request reviews (`F-18`), and separate production/development AWS accounts (`F-19`)—but several basic security and recovery gaps would fail an audit or cause a costly breach.

## Top 4 Immediate Risks (High)
1. **Unprotected Developer Accounts (`R-01`, `R-07`, Score 16)**: About 30% of developers do not have MFA enabled on GitHub (`F-09`), and two former contractors still have GitHub access (`F-13`).
2. **Backup & Recovery Mismatch (`R-05`, `R-06`, Score 15 / 12)**: Daily database backups have never been tested (`F-12`) and risk losing 24 hours of data against the CTO's 1-hour target (`F-22`).
3. **Non-Expiring Tokens in CI (`R-02`, Score 15)**: Personal access tokens never expire and some sit in CI variables (`F-10`).
4. **Unmanaged Laptops (`R-03`, Score 12)**: None of our 50 laptops have central device management or enforced disk encryption (`F-07`, `F-16`).

## 60-Day Action Plan
- **Days 1–14**: Enforce GitHub MFA (`A-01`).
- **Days 15–30**: Remove ex-contractor access and start quarterly reviews (`A-04`), enforce token expiry/secret scanning (`A-02`), lock down S3 public access (`A-11`), publish Slack data-handling rules (`A-09`), and complete vendor reviews (`A-12`).
- **Days 31–45**: Enable database Point-in-Time Recovery and run a live restore test (`A-03`), complete the asset inventory (`A-05`), and add tenant-isolation tests to CI (`A-10`).
- **Days 46–60**: Roll out laptop MDM and disk encryption (`A-06`), approve the Incident Response playbook with a tabletop exercise (`A-07`), and reach ≥95% security training with phishing simulations (`A-08`).
