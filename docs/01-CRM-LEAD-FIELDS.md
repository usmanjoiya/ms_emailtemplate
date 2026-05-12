# Custom fields on `crm.lead`

All templates read from these fields (with `ctx` overrides supported—see [03-QWEB-AND-BRANDING.md](03-QWEB-AND-BRANDING.md)).

## Minimum required

| Field label | Technical name | Type | Example |
|-------------|----------------|------|---------|
| Workspace Name | `x_workspace_name` | Char | Roofing Workspace |
| Industry Name | `x_industry_name` | Char | Roofing |
| Login URL | `x_login_url` | Char | `https://client.mountsol.org/web/login` |
| Username | `x_username` | Char | `client@email.com` |
| Temporary Password | `x_password` | Char | Set at runtime only |
| Dashboard URL | `x_dashboard_url` | Char | `https://client.mountsol.org/web` |

## Recommended additional

| Field label | Technical name | Type | Example |
|-------------|----------------|------|---------|
| Trial Days | `x_trial_days` | Integer | 15 |
| Trial End Date | `x_trial_end_date` | Date | 2026-05-22 |
| Plan Name | `x_plan_name` | Char | Trial |
| Company Workspace URL | `x_company_workspace_url` | Char | `https://roofing-client.mountsol.org` |
| Support URL | `x_support_url` | Char | `https://mountsol.org/support` |
| Upgrade URL | `x_upgrade_url` | Char | `https://mountsol.org/plans` |
| Docs URL | `x_docs_url` | Char | `https://mountsol.org/docs` |
| Assigned Consultant Name | `x_assigned_consultant_name` | Char | MountSol Team |
| Assigned Consultant Email | `x_assigned_consultant_email` | Char | `support@mountsol.org` |
| Modules Summary | `x_modules_summary` | Text | CRM, Sales, Projects, Field Service, Accounting |

## Python reference (`models/crm_lead.py`)

The addon implements the above on `crm.lead` via `_inherit`. If your project already defines overlapping `x_*` names, merge carefully (one field, one definition) before installing.

## If you use another model later

If a dedicated SaaS/workspace model becomes the source of truth, prefer **related** or **computed** fields on `crm.lead` instead of duplicating data long term. For MVP email rendering, storing values on the lead is acceptable.
