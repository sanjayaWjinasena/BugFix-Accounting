"""17.0.0.0.163: accounting records chosen in Settings instead of found by name.

Fills the new company settings once, per company, with what the old name lookups found:
- Cash Issued / TP Vendor Bills journals: the journals with those names of that
  company;
- Budget Revenue / Expense Positions: that company's budgetary positions named
  "Revenue" / "Expenses";
- Casting Categories (Costing Work Sheet): the product categories named "RM-GE-26";
- EPF employer / EPF employee / ETF rules: the salary rules named "EPF 12%" / "EPF 8%"
  / "ETF 3%" (payroll journal items carry the rule name, so any rule with that name
  matches).
A value that is already set is never changed. Every result is logged.
"""

import logging

from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)

JOURNALS = (
    ("cash_issued_journal_id", "Cash Issued"),
    ("tp_vendor_bills_journal_id", "TP Vendor Bills"),
)
POSITIONS = (
    ("budget_revenue_post_ids", "Revenue"),
    ("budget_expense_post_ids", "Expenses"),
)
RULES = (
    ("epf_employer_rule_id", "EPF 12%"),
    ("epf_employee_rule_id", "EPF 8%"),
    ("etf_rule_id", "ETF 3%"),
)


def migrate(cr, version):
    if not version:
        return
    env = api.Environment(cr, SUPERUSER_ID, {"active_test": False})
    categories = env["product.category"].search([("name", "=", "RM-GE-26")])
    rules = {
        fname: env["hr.salary.rule"].search([("name", "=", name)], limit=1)
        for fname, name in RULES
    }
    for company in env["res.company"].search([]):
        vals = {}
        for fname, name in JOURNALS:
            if company[fname]:
                continue
            journal = env["account.journal"].search(
                [("name", "=", name), ("company_id", "=", company.id)], limit=1
            )
            if journal:
                vals[fname] = journal.id
            _logger.info(
                "BugFix-Accounting settings, %s: %s journal %s",
                company.name,
                name,
                journal.display_name or "NOT FOUND",
            )
        for fname, name in POSITIONS:
            if company[fname]:
                continue
            posts = env["account.budget.post"].search(
                [("name", "=", name), ("company_id", "=", company.id)]
            )
            if posts:
                vals[fname] = [(6, 0, posts.ids)]
            _logger.info(
                "BugFix-Accounting settings, %s: budget position %s: %s found",
                company.name,
                name,
                len(posts),
            )
        if not company.costing_excluded_categ_ids:
            if categories:
                vals["costing_excluded_categ_ids"] = [(6, 0, categories.ids)]
            _logger.info(
                "BugFix-Accounting settings, %s: casting categories: %s found",
                company.name,
                len(categories),
            )
        for fname, name in RULES:
            if company[fname]:
                continue
            if rules[fname]:
                vals[fname] = rules[fname].id
            _logger.info(
                "BugFix-Accounting settings, %s: salary rule %s %s",
                company.name,
                name,
                "found" if rules[fname] else "NOT FOUND",
            )
        if vals:
            company.write(vals)
