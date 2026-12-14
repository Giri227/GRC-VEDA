# Scope, Roles, and Risk Scoring Methodology

## 1. Company & Scope
- **Organization**: ApexSaaS (fictional 50-person B2B SaaS company in Bengaluru, ~60% remote, ~140 business customers).
- **Primary Framework**: ISO/IEC 27001:2022 (paraphrased references; marked `verify` where exact clause/control text is not directly verified from the paid standard).
- **Secondary Framework**: AICPA Trust Services Criteria (SOC 2 Security and Confidentiality, 2017 revised 2022; marked `verify`).
- **Out of Scope**: Payment card processing (handled by external processor per `F-02`).

## 2. Governance Roles
| Role | Responsibility |
| :--- | :--- |
| **CEO** | Risk Owner (accepts residual risk, approves policies) |
| **CTO** | Security Lead (owns technical controls, AWS, GitHub, Incident Response) |
| **Head of People** | Owns onboarding/offboarding coordination (`F-13`) and security training (`F-14`) |
| **Part-time IT Admin** | Owns laptop inventory (`F-11`), MDM/disk encryption (`F-07`, `F-16`), and account provisioning |
| **GRC Analyst** | Maintains risk register, control assessment, CAP tracker, policies, BIA, and traceability |

## 3. Risk Scoring Scale (Frozen)
Likelihood (`L`) and Impact (`I`) are each scored `1–5`. **Inherent Risk Score = L × I**.

- **1–4**: Low (L)
- **5–9**: Medium (M)
- **10–16**: High (H)
- **20–25**: Critical (C)
- *Note on arithmetic*: Scores `17–19` cannot occur because no pair of integers in `[1, 5]` multiplies to 17, 18, or 19.
- **Residual Risk Rule**: Residual risk is only populated when a **named control** reduces likelihood or impact. Until the corresponding Corrective Action Plan (CAP) item is verified complete, residual scores are **targets**, not current reality.
