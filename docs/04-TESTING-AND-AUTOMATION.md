# Testing and automation (triggers)

## Sample `crm.lead` for render testing

Fill a **test** lead (no real customer PII) with:

| Field | Sample value |
|-------|----------------|
| `x_workspace_name` | Roofing Workspace |
| `x_industry_name` | Roofing |
| `x_login_url` | `https://demo.mountsol.org/web/login` |
| `x_username` | `client@example.com` |
| `x_password` | Use a throwaway test password only |
| `x_dashboard_url` | `https://demo.mountsol.org/web` |
| `x_trial_days` | 15 |
| `x_plan_name` | Trial |
| `x_support_url` | `https://mountsol.org/support` |
| `x_upgrade_url` | `https://mountsol.org/plans` |
| `x_docs_url` | `https://mountsol.org/docs` |
| `x_assigned_consultant_name` | MountSol Team |
| `x_assigned_consultant_email` | `support@mountsol.org` |
| `x_modules_summary` | CRM, Sales, Projects, Field Service, Accounting, Contacts |

Also test **with `x_trial_end_date` empty** on the expiry template to confirm no traceback.

## Render checklist

For each of the six templates ([02-EMAIL-TEMPLATES-SPEC.md](02-EMAIL-TEMPLATES-SPEC.md)):

1. Open the template in **Settings → Technical → Email → Templates** (or send from CRM composer using that template).
2. Preview or send to a test mailbox.
3. Confirm links resolve and accent/branding looks acceptable in a major client (e.g. Outlook + Gmail).

## Automation: where to configure in Odoo

Email sending is usually wired with **Automated Actions** (`base.automation`) and sometimes **Scheduled Actions** (`ir.cron`), under **Settings** with **developer mode** if required:

**Settings → Technical → Automation → Automated Actions**

Suggested mapping (tune to your CRM stages/flags):

| Template | Typical trigger |
|----------|-----------------|
| Trial invite | On create or on write when “workspace ready” stage/flag is set |
| Trial activated welcome | On write when “trial active” is set |
| Dashboard login credentials | Server action “Send email” with this template; manual or automation |
| Plan upgrade offer | Time-based or marketing rule; often cron + domain |
| Trial expiry reminder | **Scheduled** job (daily): domain on `x_trial_end_date` within N days |
| Onboarding follow-up | Delayed cron (e.g. days after create) or boolean “needs onboarding” |

## Avoid accidental spam

- Test automations on a **copy** of the database first.
- Use **domains** on automations (e.g. only leads with `x_workspace_name` set).
- For expiry, use a single daily cron with a narrow domain instead of per-lead timers unless you have a proven pattern.

## Optional: version-controlled automations

You can add XML records for `base.automation` and `ir.actions.server` that call `mail.template.send_mail` with the template XML ID—keeps staging and production aligned. Coordinate with developers for exact domains and trigger moments.

## Main dynamic values (summary)

```text
workspace_name
industry_name
login_url
username
password
dashboard_url
trial_days
trial_end_date
plan_name
support_url
upgrade_url
docs_url
consultant_name
consultant_email
modules_summary
```

Pass overrides via `ctx` when sending programmatically if the lead record should not store every value.
