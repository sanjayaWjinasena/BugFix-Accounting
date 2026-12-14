from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    cash_issued_journal_id = fields.Many2one(
        related="company_id.cash_issued_journal_id", readonly=False
    )
    tp_vendor_bills_journal_id = fields.Many2one(
        related="company_id.tp_vendor_bills_journal_id", readonly=False
    )
    budget_revenue_post_ids = fields.Many2many(
        related="company_id.budget_revenue_post_ids", readonly=False
    )
    budget_expense_post_ids = fields.Many2many(
        related="company_id.budget_expense_post_ids", readonly=False
    )
    costing_excluded_categ_ids = fields.Many2many(
        related="company_id.costing_excluded_categ_ids", readonly=False
    )
    epf_employer_rule_id = fields.Many2one(
        related="company_id.epf_employer_rule_id", readonly=False
    )
    epf_employee_rule_id = fields.Many2one(
        related="company_id.epf_employee_rule_id", readonly=False
    )
    etf_rule_id = fields.Many2one(related="company_id.etf_rule_id", readonly=False)
