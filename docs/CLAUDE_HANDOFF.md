# Handoff for Claude (copy-paste)

Use the **section below the line** as your first message to Claude in a new chat. Attach or include the whole `mountsol_saas_email` folder (or paste file contents) so Claude can read `docs/*.md` and the Python files.

---

## Paste this to Claude

```text
You are implementing Odoo 19 addon `mountsol_saas_email`.

CONTEXT
- Addon adds custom SaaS fields on crm.lead (see models/crm_lead.py — already done).
- __manifest__.py lists data/saas_email_templates.xml but THAT FILE IS MISSING — you must CREATE it.
- Full product/spec is in the same repo under docs/: README.md, 00-OVERVIEW, 01-FIELDS, 02-EMAIL-TEMPLATES-SPEC, 03-QWEB-AND-BRANDING, 04-TESTING-AND-AUTOMATION. Follow them exactly.

TASK
1. Create data/saas_email_templates.xml with SIX mail.template records on crm.lead (model_id ref crm.model_crm_lead), noupdate=1, exact XML ids:
   - email_template_mountsol_trial_invite
   - email_template_mountsol_trial_activated_welcome
   - email_template_mountsol_dashboard_login_credentials
   - email_template_mountsol_plan_upgrade_offer
   - email_template_mountsol_trial_expiry_reminder
   - email_template_mountsol_onboarding_support_followup
2. Names and subjects must match docs/02-EMAIL-TEMPLATES-SPEC.md.
3. Every body_html: CDATA, start with the FULL safe t-set block from docs/03-QWEB-AND-BRANDING.md (no object.signup_url / object.login_url / object.login).
4. HTML: professional MountSol branding per docs/03 (table ~620px, inline CSS, colors #050507, #0d0d12, #e8e2cc, etc.). Industry-neutral copy.
5. Trial expiry template must work when trial_end_date is empty (use t-if or safe copy).
6. Do not put real passwords or real customer emails in XML.
7. After implementation, briefly list how to test (docs/04) and confirm manifest data path matches the file you create.

CONSTRAINTS
- Odoo importable XML only; not standalone HTML files.
- Only change files inside this addon unless the user says otherwise.

Deliver the complete data/saas_email_templates.xml content (and any small fixes to __manifest__ if needed).
```

---

## What you attach for Claude

Minimum so Claude succeeds:

1. Entire folder **`mountsol_saas_email/`** (zip it, or add to a repo and share the repo), **or**
2. Paste these files into the chat:  
   `__manifest__.py`, `models/crm_lead.py`, and all of **`docs/*.md`**.

## What is already done vs missing

| Item | Status |
|------|--------|
| `models/crm_lead.py` with `x_*` fields | Done |
| `__manifest__.py` with `data/saas_email_templates.xml` | Done (expects file) |
| `data/saas_email_templates.xml` | **Missing — Claude should create** |
| Markdown specs in `docs/` | Done |

## Optional follow-up for Claude (second message)

If you also want automations in XML:

```text
After templates work, add optional data/automation_mountsol_email.xml with base.automation and/or ir.cron examples ONLY if I confirm domains and trigger rules — do not spam production.
```

---

## File path on disk (this machine / Cursor project)

`C:\Users\MT\.cursor\projects\C-Users-MT-AppData-Local-Temp-abd4bde4-d2e8-4b24-bc86-ead048fb18a7\mountsol_saas_email\`

Copy that folder to your real Odoo addons path before giving it to Claude in a project that contains your full codebase.
