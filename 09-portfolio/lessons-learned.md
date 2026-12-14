# Lessons Learned — ApexSaaS GRC Capstone

## 1. Separating Inherent Risk from Control Assumptions
Early in the assessment, I tended to score risks like `R-11` (cross-tenant data leakage) as `3×5 = 15 (High)` by default. After reviewing our actual engineering practices—specifically mandatory pull-request reviews (`F-18`) and separate production/development AWS accounts (`F-19`)—I realized the **impact** remained catastrophic (`5`), but the **likelihood** was lower (`2`), resulting in `2×5 = 10 (High)`. Documenting *why* a score is `2` instead of `3` forced me to tie every rating to a concrete Fact ID (`F-xx`).

## 2. Why "Zero Orphans" Matters More Than Templates
Copying generic policy templates creates impressive-looking PDFs that fail basic audit traceability. By enforcing a strict rule—every Risk (`R-xx`) must trace to a Control (`C-xx`), Gap (`G-xx`), Action (`A-xx`), and Policy Clause (`P-xx.y`)—our automated checks (`check_ids.py`, `check_links.py`, `check_viewer.py`) immediately caught 5 orphaned risks (`R-09`–`R-13`) and a clause-numbering mismatch between the Markdown policies and the HTML viewer.

## 3. Residual Risk Is a Target Until Verified
It is tempting to mark residual risk as "Low" as soon as an action is written down. Keeping residual scores explicitly labeled as **targets** until `A-01`–`A-12` have verified evidence (such as `EV-01_MFA_Enforced.png` or a timed database restore log for `A-03`) prevents false assurance.

## 4. What Still Needs Human Review
Automation can prove structural integrity (`13` risks, `26` arithmetic products, `20` clauses, `0` orphans), but it cannot validate whether an ISO 27001:2022 or SOC 2 mapping is accurate, or whether a vendor's public trust page actually supports its claimed attestation. Those remain essential human review gates.
