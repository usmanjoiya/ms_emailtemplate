# Overview and install

## Purpose

MountSol MVP SaaS Kit uses **reusable, industry-neutral** email templates on **`crm.lead`**. The same templates serve Roofing, Cleaning, HVAC, Construction, Field Service, Real Estate, Retail, Manufacturing, and future workspaces—dynamic text comes from custom fields or `ctx`, not hardcoded industry names in XML logic.

## What this addon provides

- **Python:** `_inherit` on `crm.lead` with MountSol SaaS custom fields (`x_*`).
- **Data (when implemented):** `data/saas_email_templates.xml` — six `mail.template` records importable on install/upgrade.

> If `data/saas_email_templates.xml` is not yet in the repo, use [02-EMAIL-TEMPLATES-SPEC.md](02-EMAIL-TEMPLATES-SPEC.md) and [03-QWEB-AND-BRANDING.md](03-QWEB-AND-BRANDING.md) to implement it.

## Module layout

```text
mountsol_saas_email/
  __init__.py
  __manifest__.py
  models/
    __init__.py
    crm_lead.py
  data/
    saas_email_templates.xml   # six mail.template records
  docs/
    README.md
    00-OVERVIEW-AND-INSTALL.md
    ...
```

## Dependencies

- `crm`
- `mail` (declared explicitly; `crm` already depends on `mail` in standard Odoo)

## Manifest snippet

```python
'depends': ['crm', 'mail'],
'data': [
    'data/saas_email_templates.xml',
],
```

## Install (staging first)

1. Copy the `mountsol_saas_email` folder into your Odoo **addons path**.
2. **Apps** → Update Apps List → search **MountSol SaaS Email Templates** → Install (or upgrade if already installed).
3. **Settings → Technical → Email → Templates** — confirm the six MountSol templates exist (see [02-EMAIL-TEMPLATES-SPEC.md](02-EMAIL-TEMPLATES-SPEC.md) for names and XML IDs).
4. Configure **Automated Actions** / **Scheduled Actions** as in [04-TESTING-AND-AUTOMATION.md](04-TESTING-AND-AUTOMATION.md).

## Safety (non-negotiable)

- Do not use `object.signup_url`, `object.login_url`, or `object.login` on `crm.lead` (they are not valid fields).
- Do not commit real customer emails or real passwords in XML or test fixtures.
- Prefer safe QWeb patterns from [03-QWEB-AND-BRANDING.md](03-QWEB-AND-BRANDING.md).

## Deliverables checklist

1. `data/saas_email_templates.xml` with six templates and `noupdate="1"`.
2. `models/crm_lead.py` with all required `x_*` fields (or confirmed equivalents).
3. `__manifest__.py` listing the data file.
4. Render test on a sample `crm.lead` ([04-TESTING-AND-AUTOMATION.md](04-TESTING-AND-AUTOMATION.md)).
5. Documented trigger strategy per template.
