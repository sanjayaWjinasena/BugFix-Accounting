from odoo import fields, models

# NOTE (v0.0.143): the Many2one(s) cre / created_from_npo_no /
# created_from_pr_no /
# many2one_field_4CPvU / many2one_field_rpsBC were MOVED to
# BugFix-Purchase v0.1.0.178.
# Their comodel is owned by a DOWNSTREAM module; declared here they were
# `_unknown` for the whole upgrade-mode registry build (see BugFix-Purchase
# models/upstream_link_fields.py). Do NOT re-add them here.

# v0.0.148: fields that exist on account.move are NOT declared here.
# account.bank.statement.line _inherits account.move, so Odoo adds them automatically as
# related='move_id.<name>' (as on Clear-DB). Declaring them here replaced that link with
# an always-empty plain field.


class AccountBankStatementLine(models.Model):
    _inherit = "account.bank.statement.line"

    boolean_field_A32jc = fields.Boolean(string="New Checkbox (A32jc)", store=False)
    boolean_field_E4oM7 = fields.Boolean(string="New Checkbox (E4oM7)", store=False)
    boolean_field_EoMg9 = fields.Boolean(string="New Checkbox (EoMg9)", store=False)
    boolean_field_MVlhn = fields.Boolean(string="New Checkbox (MVlhn)", store=False)
    boolean_field_RIlaO = fields.Boolean(string="New Checkbox (RIlaO)", store=False)
    boolean_field_XzV6D = fields.Boolean(string="New Checkbox (XzV6D)", store=False)
    boolean_field_bnVim = fields.Boolean(string="New Checkbox (bnVim)", store=False)
    boolean_field_djczB = fields.Boolean(string="New Checkbox (djczB)", store=False)
    boolean_field_qcQya = fields.Boolean(string="New Checkbox (qcQya)", store=False)
    boolean_field_xNbhc = fields.Boolean(string="New Checkbox (xNbhc)", store=False)
    boolean_field_xud0H = fields.Boolean(string="New Checkbox (xud0H)", store=False)
    boolean_field_ydmJ5 = fields.Boolean(string="New Checkbox (ydmJ5)", store=False)
    boolean_field_ygnit = fields.Boolean(string="New Checkbox (ygnit)", store=False)
    char_field_FnRNH = fields.Char(string="New Text", store=False)
    co = fields.Many2one("consignment_header", store=False)
    create_from_transfer = fields.Many2one("stock.picking", store=False)
    created_from_consignment_2 = fields.Many2one("consignment_header", store=False)
    created_from_tp_invoice = fields.Many2one(
        "tp_invoice_header", string="Created From TP Invoice", store=False
    )
    created_transfer = fields.Many2one("stock.picking", store=False)
    float_field_5tma1 = fields.Float(string="New Decimal", store=False)
    many2one_field_6HjHy = fields.Many2one(
        "account.move", string="Journal Entry", store=False
    )
    many2one_field_6Sjmv = fields.Many2one(
        "stock.picking", string="Transfer", store=False
    )
    many2one_field_A197A = fields.Many2one(
        "consignment_header", string="Consignment Header", store=False
    )
    many2one_field_B4ibh = fields.Many2one(
        "project.project", string="Project", store=False
    )
    many2one_field_KKFaY = fields.Many2one(
        "tp_invoice_header", string="TP Invoice Header", store=False
    )
    many2one_field_L9MIu = fields.Many2one(
        "sales_report_type", string="Sales Report Type", store=False
    )
    many2one_field_P4o2n = fields.Many2one(
        "project.project", string="Project", store=False
    )
    many2one_field_PJkjM = fields.Many2one("lc_header", string="LC Header", store=False)
    many2one_field_R46Ke = fields.Many2one(
        "project.project", string="Project", store=False
    )
    many2one_field_TEK9K = fields.Many2one(
        "stock.picking", string="Transfer", store=False
    )
    many2one_field_XhwuI = fields.Many2one(
        "purchase.order", string="Purchase Order", store=False
    )
    many2one_field_aIXMs = fields.Many2one(
        "tp_invoice_header", string="TP Invoice Header", store=False
    )
    many2one_field_ffAE3 = fields.Many2one(
        "account.move", string="Journal Entry", store=False
    )
    many2one_field_jslCp = fields.Many2one(
        "consignment_header", string="Consignment Header", store=False
    )
    many2one_field_mULOh = fields.Many2one(
        "account.move", string="Journal Entry", store=False
    )
    many2one_field_mucWu = fields.Many2one(
        "consignment_header", string="Consignment Header", store=False
    )
    many2one_field_re1H2 = fields.Many2one(
        "sale.order", string="Sales Order", store=False
    )
    many2one_field_tpCkS = fields.Many2one(
        "project.project", string="Project", store=False
    )
    many2one_field_vAeTQ = fields.Many2one(
        "project.project", string="Project", store=False
    )
    many2one_field_xkSx5 = fields.Many2one(
        "account.move", string="Journal Entry", store=False
    )
    project_no_1 = fields.Many2one("project.project", string="Project No", store=False)
    project_no_settle_1 = fields.Many2one(
        "project.project", string="Project No Settle", store=False
    )
    related_field_1JsOz = fields.Boolean(
        string="New Related Field (1JsOz)", readonly=True, store=False
    )
    related_field_7SPn1 = fields.Boolean(
        string="New Related Field (7SPn1)", readonly=True, store=False
    )
    related_field_DBwI2 = fields.Selection(
        [], string="New Related Field (DBwI2)", readonly=True, store=False
    )
    related_field_QgLxV = fields.Boolean(
        string="New Related Field (QgLxV)", readonly=True, store=False
    )
    related_field_T4rIR = fields.Selection(
        [], string="New Related Field (T4rIR)", readonly=True, store=False
    )
    related_field_VMbnh = fields.Boolean(
        string="New Related Field (VMbnh)", readonly=True, store=False
    )
    related_field_bRYM3 = fields.Selection(
        [], string="New Related Field (bRYM3)", readonly=True, store=False
    )
    related_field_m4xKC = fields.Selection(
        [], string="New Related Field (m4xKC)", readonly=True, store=False
    )
    related_field_nIq3I = fields.Selection(
        [], string="New Related Field (nIq3I)", readonly=True, store=False
    )
    related_field_nQx1u = fields.Boolean(
        string="New Related Field (nQx1u)", readonly=True, store=False
    )
    related_field_pSJXo = fields.Char(
        string="New Related Field (pSJXo)", readonly=True, store=False
    )
    related_field_v5UEx = fields.Boolean(
        string="New Related Field (v5UEx)", readonly=True, store=False
    )
    related_field_w1zkr = fields.Selection(
        [], string="New Related Field (w1zkr)", readonly=True, store=False
    )
    related_field_yj3hQ = fields.Selection(
        [], string="New Related Field (yj3hQ)", readonly=True, store=False
    )
    selection_field_5Gimk = fields.Selection([], string="New Selection (5Gimk)", store=False)
    selection_field_KlNrV = fields.Selection([], string="New Selection (KlNrV)", store=False)
    selection_field_N6ihz = fields.Selection([], string="New Selection (N6ihz)", store=False)
