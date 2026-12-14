from odoo import fields, models


class XCustomCurrency(models.Model):
    """Studio-ported custom model custom_currency."""

    _name = "custom_currency"
    _rec_name = "name"  # Clear-DB Studio model: records are named by name
    _inherit = ["mail.activity.mixin"]
    _description = "Custom Currency"

    active = fields.Boolean()
    name = fields.Char()
    accounting_active = fields.Boolean(string="Active")
    accounting_company_id = fields.Many2one("res.company", string="Company")
    accounting_currency_id = fields.Many2one("res.currency", string="Currency")
    currency_unit = fields.Char(readonly=True)
    current_rate = fields.Float(readonly=True)
    date = fields.Date(readonly=True)
    iso_currency_code = fields.Char(string="ISO Currency Code", required=True)
    accounting_name = fields.Char(string="Name")
    sequence = fields.Integer()
    symbol = fields.Char(readonly=True)
    custom_currency_id__x_custom_currency_rate_count = fields.Integer(
        string="Custom Currency Id count",
        compute="_compute_rate_count",
        store=False,
    )

    def _compute_rate_count(self):
        """Count the rates of each currency for the "Rates" smart button."""
        counts = dict(
            self.env["custom_currency_rate"]._read_group(
                [("custom_currency_id", "in", self.ids)],
                ["custom_currency_id"],
                ["__count"],
            )
        )
        for currency in self:
            currency.custom_currency_id__x_custom_currency_rate_count = counts.get(
                currency, 0
            )


class XCustomCurrencyGap(models.Model):
    _inherit = "custom_currency"
    _rec_name = "name"  # Clear-DB Studio model: records are named by name

    active = fields.Boolean()
    name = fields.Char()
