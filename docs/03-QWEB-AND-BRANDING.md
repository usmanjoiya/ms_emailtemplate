# QWeb safety and MountSol branding

## Forbidden patterns

Do **not** reference on `crm.lead`:

- `object.signup_url`
- `object.login_url`
- `object.login`

These are not valid fields and will break rendering.

## Safe variables (paste at top of every `body_html`)

Every template should open `body_html` (inside CDATA) with this pattern so missing fields and optional `ctx` keys do not crash QWeb:

```xml
<t t-set="workspace_name" t-value="ctx.get('workspace_name') or (object._fields.get('x_workspace_name') and object.x_workspace_name) or 'MountSol Workspace'"/>
<t t-set="industry_name" t-value="ctx.get('industry_name') or (object._fields.get('x_industry_name') and object.x_industry_name) or 'your business'"/>

<t t-set="login_url" t-value="ctx.get('login_url') or (object._fields.get('x_login_url') and object.x_login_url) or 'https://mountsol.org/login'"/>
<t t-set="username" t-value="ctx.get('username') or (object._fields.get('x_username') and object.x_username) or object.email_from or (object.partner_id and object.partner_id.email) or 'your@email.com'"/>
<t t-set="password" t-value="ctx.get('password') or (object._fields.get('x_password') and object.x_password) or 'Provided separately'"/>
<t t-set="dashboard_url" t-value="ctx.get('dashboard_url') or (object._fields.get('x_dashboard_url') and object.x_dashboard_url) or login_url"/>

<t t-set="trial_days" t-value="ctx.get('trial_days') or (object._fields.get('x_trial_days') and object.x_trial_days) or 15"/>
<t t-set="trial_end_date" t-value="ctx.get('trial_end_date') or (object._fields.get('x_trial_end_date') and object.x_trial_end_date) or ''"/>
<t t-set="plan_name" t-value="ctx.get('plan_name') or (object._fields.get('x_plan_name') and object.x_plan_name) or 'Trial'"/>

<t t-set="support_url" t-value="ctx.get('support_url') or (object._fields.get('x_support_url') and object.x_support_url) or 'https://mountsol.org/support'"/>
<t t-set="upgrade_url" t-value="ctx.get('upgrade_url') or (object._fields.get('x_upgrade_url') and object.x_upgrade_url) or 'https://mountsol.org/plans'"/>
<t t-set="docs_url" t-value="ctx.get('docs_url') or (object._fields.get('x_docs_url') and object.x_docs_url) or 'https://mountsol.org/docs'"/>

<t t-set="consultant_name" t-value="ctx.get('consultant_name') or (object._fields.get('x_assigned_consultant_name') and object.x_assigned_consultant_name) or 'MountSol Team'"/>
<t t-set="consultant_email" t-value="ctx.get('consultant_email') or (object._fields.get('x_assigned_consultant_email') and object.x_assigned_consultant_email) or 'support@mountsol.org'"/>
<t t-set="modules_summary" t-value="ctx.get('modules_summary') or (object._fields.get('x_modules_summary') and object.x_modules_summary) or 'CRM, Sales, Projects, Field Service, Accounting, and Contacts'"/>
```

Optional extension for company workspace base URL (if used in copy):

```xml
<t t-set="company_workspace_url" t-value="ctx.get('company_workspace_url') or (object._fields.get('x_company_workspace_url') and object.x_company_workspace_url) or ''"/>
```

## Using variables in the body

Text:

```xml
<t t-out="workspace_name"/>
<t t-out="industry_name"/>
<t t-out="username"/>
<t t-out="password"/>
<t t-out="trial_days"/>
<t t-out="plan_name"/>
<t t-out="modules_summary"/>
```

Links (email-safe):

```xml
<a t-att-href="login_url">Login URL</a>
<a t-att-href="dashboard_url">Login to My Dashboard</a>
<a t-att-href="support_url">Contact Support</a>
<a t-att-href="upgrade_url">View Plans</a>
<a t-att-href="docs_url">View Docs</a>
```

**Trial end date:** use `trial_end_date` only with copy that still makes sense when it is empty (e.g. conditional `t-if` wrapping a sentence, or a generic “your trial is ending soon” line).

## Brand tokens (inline CSS, table layout)

| Token | Hex |
|-------|-----|
| Background | `#050507` |
| Card background | `#0d0d12` |
| Secondary background | `#080810` |
| Border | `#1f1f2e` |
| Accent (cream/gold) | `#e8e2cc` |
| Text light | `#c8c4b8` |
| Text muted | `#888888` |

**Layout rules**

- Width about **620px**; **table-based** structure for client compatibility.
- **Inline CSS** on tables/cells; avoid external fonts.
- Avoid complex CSS (limited support in email clients).
- Professional, MountSol-branded header (wordmark text is fine if no image asset).

## XML shell reminder

```xml
<odoo>
    <data noupdate="1">
        <record id="email_template_mountsol_trial_invite" model="mail.template">
            <field name="name">MountSol Trial Invite</field>
            <field name="model_id" ref="crm.model_crm_lead"/>
            <field name="subject">Your MountSol Workspace is Ready</field>
            <field name="email_from">{{ (user.email_formatted or company.email_formatted or '') }}</field>
            <field name="email_to">{{ object.email_from or (object.partner_id and object.partner_id.email) or '' }}</field>
            <field name="body_html" type="html"><![CDATA[
                <!-- t-set block + HTML here -->
            ]]></field>
        </record>
    </data>
</odoo>
```

Adjust `email_from` / `email_to` if your Odoo 19 instance uses a different template expression style; keep subjects static unless you have verified dynamic subject rendering.
