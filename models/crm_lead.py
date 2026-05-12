# -*- coding: utf-8 -*-
from odoo import fields, models


class CrmLead(models.Model):
    _inherit = 'crm.lead'

    x_workspace_name = fields.Char(string='Workspace Name')
    x_industry_name = fields.Char(string='Industry Name')
    x_login_url = fields.Char(string='Login URL')
    x_username = fields.Char(string='Username')
    x_password = fields.Char(string='Temporary Password')
    x_dashboard_url = fields.Char(string='Dashboard URL')
    x_trial_days = fields.Integer(string='Trial Days', default=15)
    x_trial_end_date = fields.Date(string='Trial End Date')
    x_plan_name = fields.Char(string='Plan Name', default='Trial')
    x_company_workspace_url = fields.Char(string='Company Workspace URL')
    x_support_url = fields.Char(string='Support URL')
    x_upgrade_url = fields.Char(string='Upgrade URL')
    x_docs_url = fields.Char(string='Docs URL')
    x_assigned_consultant_name = fields.Char(string='Assigned Consultant Name')
    x_assigned_consultant_email = fields.Char(string='Assigned Consultant Email')
    x_modules_summary = fields.Text(string='Modules Summary')
