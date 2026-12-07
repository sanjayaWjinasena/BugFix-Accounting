"""BugFix-Accounting 17.0.0.0.158: remove the Studio test models.

x_rm_date_test ("RM Date Test") and x_test_rm_gross_margin ("Test - RM Gross Margin -
Actuals") were Studio scratch models ported with the apps. They hold no records on
production or on staging, nothing outside their own files used them, and no x_studio_
names may remain, so their code, views, actions and access rows are gone from the
module.

Odoo removes them itself at the end of the upgrade (ir.model.data._process_end deletes
every record of the module whose xml id is no longer loaded, with the uninstall flag
that allows dropping models and their fields). That only skips noupdate xml ids: on
production and staging all of them are noupdate = false, so this script changes
nothing there; on a database where one is still noupdate it is switched off here so
the same cleanup removes it.

A plain ir.model unlink() is not possible here: Odoo refuses to delete non-manual
fields outside a module uninstall ("This column contains module data and cannot be
removed!").
"""
import logging

_logger = logging.getLogger(__name__)

MODELS = ["x_rm_date_test", "x_test_rm_gross_margin"]


def migrate(cr, version):
    if not version:
        return
    cr.execute(
        """
        UPDATE ir_model_data d SET noupdate = false
         WHERE d.module = 'BugFix-Accounting' AND d.noupdate AND (
               (d.model = 'ir.model' AND d.res_id IN
                    (SELECT id FROM ir_model WHERE model = ANY(%(m)s)))
            OR (d.model = 'ir.model.fields' AND d.res_id IN
                    (SELECT id FROM ir_model_fields WHERE model = ANY(%(m)s)))
            OR (d.model = 'ir.model.access' AND d.res_id IN
                    (SELECT a.id FROM ir_model_access a
                       JOIN ir_model m ON m.id = a.model_id
                      WHERE m.model = ANY(%(m)s)))
            OR (d.model = 'ir.ui.view' AND d.res_id IN
                    (SELECT id FROM ir_ui_view WHERE model = ANY(%(m)s)))
            OR (d.model = 'ir.actions.act_window' AND d.res_id IN
                    (SELECT id FROM ir_act_window WHERE res_model = ANY(%(m)s)))
            OR (d.model = 'ir.ui.menu' AND d.res_id IN
                    (SELECT u.id FROM ir_ui_menu u
                       JOIN ir_act_window w
                         ON u.action = 'ir.actions.act_window,' || w.id
                      WHERE w.res_model = ANY(%(m)s)))
         )
        """,
        {"m": MODELS},
    )
    _logger.info(
        "BugFix-Accounting: %s noupdate xml id(s) of the Studio test models released "
        "for the end-of-upgrade cleanup",
        cr.rowcount,
    )
