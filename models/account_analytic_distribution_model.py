from odoo import fields, models


class AccountAnalyticDistributionModel(models.Model):
    _inherit = "account.analytic.distribution.model"

    # Read by the "Update Analytic Tag Parameters" automations (Sales, Purchase,
    # Accounting, Fix-repair): the matching rule's flag is copied into
    # account_mandatory on the order / invoice (line), which makes the analytic
    # distribution required. Only partner_mandatory survived on the database (as
    # x_studio_partner_mandatory); the user / product / account flags the
    # automations read were never recreated after the analytic-tag rules became
    # distribution models in Odoo 16.
    partner_mandatory = fields.Boolean(string="Partner Mandatory")
    user_mandatory = fields.Boolean(string="User Mandatory")
    product_mandatory = fields.Boolean(string="Product Mandatory")
    account_mandatory = fields.Boolean(string="Account Mandatory")
