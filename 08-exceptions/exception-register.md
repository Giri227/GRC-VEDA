# Risk Acceptance & Policy Exception Register

All policy exceptions are time-bound (maximum 90 days), require documented compensating controls, and must be approved by the Risk Owner (CTO). Expired exceptions automatically fail CI validation (`scripts/check_expiry.py`).

---

## EX-01: Legacy Webhook Ingestion Service (No SSO Support)
- **Linked Risk / Policy:** `R-07` / `P-02.2`
- **System / Asset:** Legacy Billing Webhook Worker (`prod-webhook-01`)
- **Business Justification:** Third-party payment event consumer requires a legacy OAuth client flow that does not support Google Workspace SAML SSO until v2 migration completes in Q1 2027.
- **Compensating Controls:**
  1. Isolated in a dedicated private VPC subnet with IP allowlisting restricted strictly to Stripe webhook CIDR blocks.
  2. CloudWatch alarms trigger PagerDuty alerts on any non-200 response or configuration change.
- **Approved By:** Chief Technology Officer (CTO)
- **Approval Date:** 2026-12-14
- **Expiration Date:** 2027-03-14
- **Status:** Active

---

## EX-02: Contractor Linux Workstation Pending MDM Enrollment
- **Linked Risk / Policy:** `R-03` / `P-01.1`, `P-02.4`
- **System / Asset:** 2 Temporary Frontend Contractor Laptops (`EMP-C04`, `EMP-C05`)
- **Business Justification:** Short-term 60-day UI sprint contractors working on non-production staging repos while MDM license provisioning is finalized.
- **Compensating Controls:**
  1. Verified LUKS full-disk encryption manually via signed attestation and screenshot prior to repo invite.
  2. Access restricted strictly to `staging` GitHub repositories with zero access to AWS Production or customer PII (`DPDP Sec. 8(5)`).
- **Approved By:** Chief Technology Officer (CTO)
- **Approval Date:** 2026-12-14
- **Expiration Date:** 2027-02-12
- **Status:** Active
