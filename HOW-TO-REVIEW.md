# How to Review This GRC Portfolio (60-Second Walkthrough)

1. **Open the Live Dashboard (`index.html` via GitHub Pages):**
   - Inspect the **Executive KPI Strip** on the Overview tab (`5 / 12` verified controls, inherent-to-residual risk reduction, and `0` orphan links).
   - Toggle the **5×5 Risk Heat Map** between **Inherent** and **Target Residual**, then click any Risk chip (`R-01`–`R-13`) to open the **Slide-Over Audit Inspector Drawer** and view its **Auditor Scrutiny Challenge**.
2. **Inspect End-to-End Traceability (`07-traceability/traceability-matrix.md`):**
   - Verify how every Risk traces cleanly to an atomic Fact (`F-xx`), Control (`C-xx`), Gap (`G-xx`), Action (`A-xx`), and Policy Clause (`P-xx.y`).
3. **Review Operational Policies & Governance (`03-policies/` & `08-exceptions/`):**
   - Open `03-policies/03-access-control-policy.md` to review the **RACI Matrix**, **Segregation of Duties (SoD) Matrix**, and **Day-2 Offboarding Workflow**.
   - Open `08-exceptions/exception-register.md` to see time-bound risk acceptances with compensating controls enforced by `scripts/check_expiry.py`.
4. **Verify Audit Evidence Pedigree (`09-evidence/EVIDENCE-INDEX.md`):**
   - Inspect `C-01`, `C-03`, `C-06`, `C-11`, and `C-12` to see **IPE (Information Produced by Entity)** headers with exact `gh` / `aws` CLI extraction commands and population completeness checks.
5. **Check Automated CI/CD Gates (`.github/workflows/`):**
   - Check the **Actions** tab to see `grc-validation.yml` running live validation checks.

