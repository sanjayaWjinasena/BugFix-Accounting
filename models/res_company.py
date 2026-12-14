"""Per-company records the accounting code uses, chosen in Settings.

They used to be found by name ("Cash Issued", "TP Vendor Bills", "Revenue", "Expenses",
"RM-GE-26", "EPF 12%", "EPF 8%", "ETF 3%"). The two journals are shown with the imports
settings on the Purchase page (BugFix-Purchase); the rest under Settings > Accounting >
Jinasena.
"""

from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    cash_issued_journal_id = fields.Many2one(
        "account.journal",
        help="Journal of the cash issued entries of cash purchases.",
    )
    tp_vendor_bills_journal_id = fields.Many2one(
        "account.journal",
        string="TP Vendor Bills Journal",
        help="Journal of the vendor bills posted from TP invoices.",
    )
    budget_revenue_post_ids = fields.Many2many(
        "account.budget.post",
        "res_company_budget_revenue_post_rel",
        "company_id",
        "post_id",
        string="Budget Revenue Positions",
        help="Budgetary positions counted as revenue in the project budget figures.",
    )
    budget_expense_post_ids = fields.Many2many(
        "account.budget.post",
        "res_company_budget_expense_post_rel",
        "company_id",
        "post_id",
        string="Budget Expense Positions",
        help="Budgetary positions counted as expenses in the project budget figures.",
    )
    costing_excluded_categ_ids = fields.Many2many(
        "product.category",
        "res_company_costing_excluded_categ_rel",
        "company_id",
        "categ_id",
        string="Casting Categories (Costing Work Sheet)",
        help="Component categories whose operation hours are left out of the standard "
        "labour hours in the Costing Work Sheet (machined castings).",
    )
    epf_employer_rule_id = fields.Many2one(
        "hr.salary.rule",
        string="EPF Employer Rule",
        help="Salary rule of the employer's EPF contribution (12%).",
    )
    epf_employee_rule_id = fields.Many2one(
        "hr.salary.rule",
        string="EPF Employee Rule",
        help="Salary rule of the employee's EPF contribution (8%).",
    )
    etf_rule_id = fields.Many2one(
        "hr.salary.rule",
        string="ETF Rule",
        help="Salary rule of the ETF contribution (3%).",
    )
