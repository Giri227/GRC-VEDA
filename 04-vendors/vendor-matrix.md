# Vendor Risk Matrix

All ratings use public trust pages and data terms only. Every vendor entry carries the required notice: **"Attestation claimed, report not reviewed."** *(Cites: F-20, R-13, G-12, C-12, A-12)*

| Vendor | Data Sensitivity | Authentication | Claimed Attestation | Data Residency | Incident Terms | Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **GitHub** | High (Source code, CI secrets `F-05`) | Supports SAML SSO & MFA (currently optional `F-09`) | SOC 2 Type II, ISO 27001 claimed — *attestation claimed, report not reviewed* | US (default cloud) | Public security/incident notice terms | Critical code & CI host; requires immediate MFA & PAT enforcement (`A-01`, `A-02`). |
| **Slack** | High (Customer names/screenshots pasted `F-04`) | Supports Google SSO & MFA | SOC 2 Type II, ISO 27001 claimed — *attestation claimed, report not reviewed* | US (default) | Standard SaaS breach notification | High exposure due to ad-hoc PII pasting (`F-04`); needs AUP & retention rules (`A-09`). |
| **Notion** | Medium (Internal docs, project notes) | Supports Google SSO | SOC 2 Type II, ISO 27001 claimed — *attestation claimed, report not reviewed* | US / EU options | Standard SaaS breach notification | Internal knowledge base; restrict Confidential customer data per `POL-04`. |
| **Zoom** | Medium (Meeting audio/video, screen shares) | Supports Google SSO & MFA | SOC 2 Type II, ISO 27001 claimed — *attestation claimed, report not reviewed* | Configurable regional routing | Standard SaaS breach notification | Used for customer & internal calls; enforce SSO and waiting rooms. |
| **Dropbox** | Medium (Shared files) | Supports Google SSO & MFA | SOC 2 Type II, ISO 27001 claimed — *attestation claimed, report not reviewed* | US (default) | Standard SaaS breach notification | File sharing; prohibit unencrypted Confidential customer exports. |
