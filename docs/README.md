# MountSol SaaS email templates — documentation index

These markdown files are **specification and runbook** material kept separate from Odoo XML/Python. Use them for PM handoff, developers, and QA.

| File | Contents |
|------|----------|
| [00-OVERVIEW-AND-INSTALL.md](00-OVERVIEW-AND-INSTALL.md) | Context, module layout, install/upgrade, manifest |
| [01-CRM-LEAD-FIELDS.md](01-CRM-LEAD-FIELDS.md) | Custom `crm.lead` fields (labels, technical names, types) |
| [02-EMAIL-TEMPLATES-SPEC.md](02-EMAIL-TEMPLATES-SPEC.md) | All six `mail.template` records: XML IDs, subjects, copy direction |
| [03-QWEB-AND-BRANDING.md](03-QWEB-AND-BRANDING.md) | Safe QWeb variables, usage patterns, MountSol visual tokens |
| [04-TESTING-AND-AUTOMATION.md](04-TESTING-AND-AUTOMATION.md) | Sample lead data, render checks, triggers (Automated Actions / cron) |
| [CLAUDE_HANDOFF.md](CLAUDE_HANDOFF.md) | **Copy-paste prompt** for Claude + what to attach |

**Addon technical name:** `mountsol_saas_email`  
**Odoo version target:** 19  
**Model for templates:** `crm.lead`
