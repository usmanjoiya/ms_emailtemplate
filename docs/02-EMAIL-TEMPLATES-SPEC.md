# Email templates specification (all six)

**Target model:** `crm.lead`  
**Record model in XML:** `mail.template`  
**XML root:** `<odoo><data noupdate="1">` … `</data></odoo>`  
**Model reference field:** `model_id` → `ref="crm.model_crm_lead"`

Use **generic naming** in user-facing template titles (e.g. “MountSol Trial Invite”), not industry-specific XML IDs beyond the fixed list below.

---

## Common record fields (all templates)

| XML field | Guidance |
|-----------|----------|
| `name` | Human-readable name (see each template). |
| `model_id` | `ref="crm.model_crm_lead"` |
| `subject` | Static strings below (avoid unstable dynamic subject unless verified on Odoo 19). |
| `email_from` | Example: `{{ (user.email_formatted or company.email_formatted or '') }}` |
| `email_to` | Example: `{{ object.email_from or (object.partner_id and object.partner_id.email) or '' }}` |
| `body_html` | `type="html"` with CDATA; start with safe `t-set` block from [03-QWEB-AND-BRANDING.md](03-QWEB-AND-BRANDING.md); then branded HTML. |

---

## Template 1 — MountSol Trial Invite

| Item | Value |
|------|--------|
| **External ID** | `email_template_mountsol_trial_invite` |
| **Name** | MountSol Trial Invite |
| **Subject** | Your MountSol Workspace is Ready |
| **Purpose** | Main invite after SaaS trial workspace is prepared. |

**Copy must cover**

- Welcome to MountSol; workspace is ready.
- R&D / pre-configuration for the lead’s industry (dynamic `industry_name`).
- Workspace is not blank; modules tailored for workflows.
- Credential block: Login URL, Username, Temporary password; CTA “Login to My Dashboard”.
- Reminder to change password after first login.
- Modules summary + support link.

**Required dynamic phrases**

- Title-style line: `Your <t t-out="workspace_name"/> is Ready`
- Body line: “Every module inside your trial has been researched, configured, and tailored for `<t t-out="industry_name"/>` workflows.”

---

## Template 2 — MountSol Trial Activated Welcome

| Item | Value |
|------|--------|
| **External ID** | `email_template_mountsol_trial_activated_welcome` |
| **Name** | MountSol Trial Activated Welcome |
| **Subject** | Welcome to MountSol — Your Trial is Active |
| **Purpose** | Welcome after trial/workspace activation; password optional (product decision). |

**Copy must cover**

- Trial is active; workspace created for selected industry.
- Trial duration (`trial_days`), workspace name, modules summary.
- CTA: Open workspace (`dashboard_url`).
- Support link.

**Key variables**

`workspace_name`, `industry_name`, `trial_days`, `modules_summary`, `dashboard_url`, `support_url`.

---

## Template 3 — MountSol Dashboard Login Credentials

| Item | Value |
|------|--------|
| **External ID** | `email_template_mountsol_dashboard_login_credentials` |
| **Name** | MountSol Dashboard Login Credentials |
| **Subject** | Your MountSol Dashboard Login Details |
| **Purpose** | Short standalone credentials email. |

**Copy must cover**

- Login URL (link + visible URL), username, temporary password.
- “Login to My Dashboard” button/link.
- Security line: “For security, please change your password after first login.”

---

## Template 4 — MountSol Plan Upgrade Offer

| Item | Value |
|------|--------|
| **External ID** | `email_template_mountsol_plan_upgrade_offer` |
| **Name** | MountSol Plan Upgrade Offer |
| **Subject** | Unlock More Features in Your MountSol Workspace |
| **Purpose** | Move trial users toward paid plans. |

**Plans (static copy in body)**

1. **Starter — $99/month** — Full accounting suite; SMS and mass mailing; online appointments; calendar automation; payment processing.
2. **Pro — $159/month** — Everything in Starter; GPS fleet tracking; live chat and ratings; eCommerce storefront; AI activity planning.
3. **Extreme — $259/month** — Full AI features; forecasting; CRM enrichment; advanced reporting; predictive accounting; MRP/advanced operations where applicable.

**Key variables**

`workspace_name`, `industry_name`, `upgrade_url` (CTA “View Plans”).

---

## Template 5 — MountSol Trial Expiry Reminder

| Item | Value |
|------|--------|
| **External ID** | `email_template_mountsol_trial_expiry_reminder` |
| **Name** | MountSol Trial Expiry Reminder |
| **Subject** | Your MountSol Trial Ends Soon |
| **Purpose** | Reminder before trial ends; push upgrade + support. |

**Copy must cover**

- Trial ending soon; workspace and configuration remain valuable.
- Show `trial_end_date` when present; **must render safely if empty** (no errors, neutral wording).
- CTAs: Upgrade (`upgrade_url`), Talk to Support (`support_url`).

---

## Template 6 — MountSol Onboarding Support Follow-up

| Item | Value |
|------|--------|
| **External ID** | `email_template_mountsol_onboarding_support_followup` |
| **Name** | MountSol Onboarding Support Follow-up |
| **Subject** | Need Help Setting Up Your MountSol Workspace? |
| **Purpose** | Proactive help for users who may be stuck. |

**Copy must cover**

- Offer help configuring for their workflow; dynamic workspace/industry.
- Consultant name + email; support URL; dashboard URL.

**Key variables**

`workspace_name`, `industry_name`, `consultant_name`, `consultant_email`, `support_url`, `dashboard_url`.

---

## XML ID quick list

```text
email_template_mountsol_trial_invite
email_template_mountsol_trial_activated_welcome
email_template_mountsol_dashboard_login_credentials
email_template_mountsol_plan_upgrade_offer
email_template_mountsol_trial_expiry_reminder
email_template_mountsol_onboarding_support_followup
```

Implement all six in one file, for example `data/saas_email_templates.xml`, and list it in `__manifest__.py` under `data`.
