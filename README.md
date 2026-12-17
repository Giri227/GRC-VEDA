# ApexSaaS GRC — Compliance-as-Code & Threat-Informed Governance System

[![VEDA GRC Compliance-as-Code Gate](https://github.com/Giri227/GRC-VEDA/actions/workflows/grc-validation.yml/badge.svg)](https://github.com/Giri227/GRC-VEDA/actions/workflows/grc-validation.yml)
[![Daily CISA KEV Threat Sync](https://github.com/Giri227/GRC-VEDA/actions/workflows/daily-threat-sync.yml/badge.svg)](https://github.com/Giri227/GRC-VEDA/actions/workflows/daily-threat-sync.yml)

**Live Interactive Dashboard (VEDA):** [https://Giri227.github.io/GRC-VEDA/](https://Giri227.github.io/GRC-VEDA/)

## Overview
A self-validating, Git-native Governance, Risk, and Compliance (GRC) engineering system modeled for **ApexSaaS** (a 50-person B2B SaaS startup preparing for **SOC 2 Type II**, **ISO/IEC 27001:2022**, **India's DPDP Act 2023**, and **CERT-In 2022 Directions**).

Unlike static spreadsheet portfolios, this repository enforces **Markdown as the Single Source of Truth** backed by automated Python CI gates and live CISA Known Exploited Vulnerabilities (KEV) threat correlation.

## Key Engineering & GRC Capabilities
- **Zero-Orphan Traceability Engine:** Enforces strict relational links across `Fact (F-xx) → Risk (R-xx) → Control (C-xx) → Gap (G-xx) → Action (A-xx) → Policy Clause (P-xx.y)`.
- **Compliance-as-Code CI/CD (`scripts/` + GitHub Actions):** Automatically validates ID integrity (`check_ids.py`), arithmetic risk math (`check_links.py`), HTML viewer sync (`check_viewer.py`), and policy/exception expiration deadlines (`check_expiry.py`) on every push.
- **Threat-Informed Risk Sync (`scripts/sync_cves.py`):** Daily GitHub Action pulling CISA's KEV catalog, filtered strictly to ApexSaaS's stack (`AWS`, `PostgreSQL`, `GitHub`, `Slack`, `Google`, `Zoom`, `Linux`) and mapped to active Risk/Control IDs (`00-threats/live-kev-watch.md`).
- **Audit-Grade IPE Evidence (`09-evidence/`):** CLI-extracted verification artifacts with System of Record, query commands, timestamps, and population completeness checks (`10 / 12` CAPs verified; `2` open on the Q1 2027 roadmap: `A-06`, `A-08`).
- **Risk Appetite, SoD & Exception Governance:** Includes formal Risk Appetite escalation thresholds, a Segregation of Duties matrix, a time-bound Exception Register (`08-exceptions/`), and a documented Decision Log.

## Quick Start for Reviewers
See **[HOW-TO-REVIEW.md](HOW-TO-REVIEW.md)** for a 60-second walkthrough of the live dashboard, traceability matrix, and CI gates.

## Author
**Giridhar Pai**
- LinkedIn: https://www.linkedin.com/in/giridharpai227/
- Email: giridharpai22@gmail.com
