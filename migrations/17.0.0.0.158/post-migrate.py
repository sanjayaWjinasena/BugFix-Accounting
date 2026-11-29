"""BugFix-Accounting 17.0.0.0.158: remove the Studio test models.

x_rm_date_test ("RM Date Test") and x_test_rm_gross_margin ("Test - RM Gross Margin -
Actuals") were Studio scratch models ported with the apps. They hold no records on
production or on staging, nothing outside their own files used them, and no x_studio_
names may remain, so their code, views, actions and access rows are gone from the
module.

Odoo removes a model whose code is gone only through its non-noupdate xmlids, and
model_x_test_rm_gross_margin was pinned in a noupdate file, so the records are removed
here: menus and window actions opening the models, their views, then the ir.model
records (which drops the tables, fields, access rows, rules and server actions).
Idempotent.
"""
import logging

from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)

MODELS = ("x_rm_date_test", "x_test_rm_gross_margin")


def migrate(cr, version):
    if not version:
        return
    env = api.Environment(cr, SUPERUSER_ID, {"active_test": False})
    models = env["ir.model"].search([("model", "in", MODELS)])
    if not models:
        return
    actions = env["ir.actions.act_window"].search([("res_model", "in", MODELS)])
    if actions:
        env["ir.ui.menu"].search(
            [("action", "in", [f"ir.actions.act_window,{a}" for a in actions.ids])]
        ).unlink()
        actions.unlink()
    env["ir.ui.view"].search([("model", "in", MODELS)]).unlink()
    names = models.mapped("model")
    models.unlink()
    _logger.info("BugFix-Accounting: removed Studio test models %s", ", ".join(names))
