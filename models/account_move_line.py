from odoo import api, fields, models
from odoo.osv import expression


class AccountMoveLine(models.Model):
    _inherit = "account.move.line"

    aaa = fields.Char(string="AAA", readonly=True, store=False)
    account_mandatory = fields.Boolean()
    analytic_group = fields.Many2one("account.analytic.plan")
    beneficiary_id = fields.Char(
        string="Beneficiary ID",
        related="contract_id.employee_id.identification_id",
        store=True,
        readonly=True,
    )
    beneficiary_name = fields.Char(
        string="Beneficiary Name",
        related="contract_id.employee_id.name",
        store=True,
        readonly=True,
    )
    category = fields.Many2one("project_category")
    contract_id = fields.Many2one("hr.contract", string="Contract Id")
    accounting_credit_limit = fields.Float(
        string="Credit Limit",
        related="partner_id.credit_limit",
        store=True,
        readonly=True,
    )
    credit_limit_2 = fields.Float(
        compute="_compute_credit_limit_2",
        store=False,
        readonly=True,
    )
    customer_group_type = fields.Selection(
        string="Customer Group Type",
        related="partner_id.customer_group.group_type",
        store=True,
        readonly=True,
    )
    employers_contribution = fields.Float(
        string="Employer's Contribution",
        compute="_compute_employers_contribution",
        store=True,
        readonly=True,
    )
    epf_number = fields.Char(
        string="EPF Number",
        related="contract_id.employee_id.epf_no",
        store=True,
        readonly=True,
    )
    etf_number = fields.Char(
        string="ETF Number",
        related="contract_id.employee_id.etf_no",
        store=True,
        readonly=True,
    )
    initials = fields.Char(
        string="Initials",
        related="contract_id.initial",
        store=True,
        readonly=True,
    )
    accounting_invoice_date = fields.Date(
        string="Invoice Date", related="move_id.invoice_date", store=True, readonly=True
    )
    journal = fields.Many2one(
        "account.move", string="Journal", readonly=True, related="move_id", store=True
    )
    journal_type = fields.Selection(
        string="Journal Type",
        related="move_id.journal_type",
        store=True,
        readonly=True,
    )
    many2one_field_kiSUJ = fields.Many2one(
        "sales_report_type", string="Sales Report Type"
    )
    members_contribution = fields.Float(
        string="Member's Contribution",
        compute="_compute_members_contribution",
        store=True,
        readonly=True,
    )
    nic_number = fields.Char(
        string="NIC Number",
        related="contract_id.employee_id.identification_id",
        store=True,
        readonly=True,
    )
    occupation_code = fields.Char(
        string="New Related Field",
        related="contract_id.employee_id.occupation_code",
        store=True,
        readonly=True,
    )
    partner = fields.Many2one(
        "res.partner",
        string="Partner",
        related="move_id.partner_id",
        store=True,
        readonly=True,
    )
    payment_status = fields.Selection(
        string="Payment Status",
        related="move_id.payment_state",
        store=True,
        readonly=True,
    )
    pr_type = fields.Selection(
        string="PR Type",
        related="move_id.purchase_type",
        store=True,
        readonly=True,
    )
    product_category = fields.Many2one(
        "product.category",
        string="Product Category",
        related="product_id.categ_id",
        store=False,
        readonly=True,
    )
    project_no = fields.Many2one(
        "project.project",
        string="Project No",
        related="move_id.project_no",
        store=True,
        readonly=True,
    )
    purchase_order = fields.Char(
        string="Purchase Order",
        related="purchase_order_id.name",
        store=True,
        readonly=True,
    )
    purpose_code = fields.Char(
        string="Purpose Code",
        related="contract_id.employee_id.purpose_code",
        store=True,
        readonly=True,
    )
    related_field_5LBku = fields.Char(
        string="New Related Field (5LBku)", readonly=True, store=False
    )
    related_field_5j5_1isv2aad6 = fields.Char(
        string="New Related Field (5j5_1isv2aad6)",
        related="contract_id.employee_id.occupation_code",
        store=True,
        readonly=True,
    )
    related_field_CQ41C = fields.Many2one(
        "product.product",
        string="New Related Field (CQ41C)",
        compute="_compute_template_first_variant",
        store=False,
        readonly=True,
    )
    related_field_CvPMn = fields.Char(
        string="New Related Field (CvPMn)",
        related="product_id.many2one_field_8eWzY.item_ids.price",
        store=False,
        readonly=True,
    )
    related_field_FWW4G = fields.Float(string="New Related Field (FWW4G)", readonly=True)
    related_field_HFHrh = fields.Char(
        string="New Related Field (HFHrh)", readonly=True, store=False
    )
    related_field_HO3gE = fields.Char(
        string="New Related Field (HO3gE)", readonly=True, store=False
    )
    related_field_MnJZJ = fields.Char(
        string="New Related Field (MnJZJ)", readonly=True, store=False
    )
    related_field_Nf3SX = fields.Float(string="New Related Field (Nf3SX)", readonly=True)
    related_field_SORzX = fields.Integer(
        string="New Related Field (SORzX)",
        related="move_id.journal_id.id",
        store=True,
        readonly=True,
    )
    related_field_VzwUx = fields.Integer(
        string="New Related Field (VzwUx)",
        related="move_id.journal_id.id",
        store=True,
        readonly=True,
    )
    related_field_WVIs6 = fields.Char(
        string="New Related Field (WVIs6)",
        compute="_compute_related_field_WVIs6",
        store=False,
        readonly=True,
    )
    related_field_X2pdt = fields.Float(
        string="New Related Field (X2pdt)",
        related="product_id.many2one_field_8eWzY.item_ids.fixed_price",
        store=True,
        readonly=True,
    )
    related_field_aD9tj = fields.Float(
        string="New Related Field (aD9tj)",
        related="product_id.many2one_field_8eWzY.item_ids.fixed_price",
        store=True,
        readonly=True,
    )
    related_field_e9NHB = fields.Char(string="New Related Field (e9NHB)", readonly=True)
    related_field_kbp8y = fields.Char(
        string="New Related Field (kbp8y)",
        compute="_compute_template_first_variant",
        store=False,
        readonly=True,
    )
    related_field_lBjdh = fields.Float(
        string="New Related Field (lBjdh)",
        related="product_id.list_price",
        store=False,
        readonly=True,
    )
    # TODO: related_field_zy8mz = fields.One2many(...) -- Studio inverse name
    # unknown; port from Clear-DB manually.
    sales_report_type = fields.Many2one(
        "sales_report_type", string="Report Type (S- Incentive Calculation)"
    )
    sales_team = fields.Many2one(
        "crm.team",
        string="Sales Team",
        related="move_id.team_id",
        store=True,
        readonly=True,
    )
    status = fields.Selection(
        string="Status", related="move_id.state", store=True, readonly=True
    )
    status_1 = fields.Selection(
        string="Status", related="move_id.state", store=True, readonly=True
    )
    surname = fields.Char(
        string="Surname",
        related="contract_id.surname",
        store=True,
        readonly=True,
    )
    swift_code = fields.Char(
        string="Swift Code",
        related="contract_id.employee_id.bank_account_id.swift_code",
        store=True,
        readonly=True,
    )
    tags = fields.Many2many(
        "misc_charge_codes",
        "account_move_line_tags_rel",
        "account_id",
        "misc_charge_codes_id",
    )
    tax = fields.Monetary(
        string="Tax",
        readonly=True,
        currency_field="currency_id",
        related="move_id.amount_tax",
        store=True,
    )
    to_account = fields.Char(
        string="To Account",
        related="contract_id.employee_id.bank_account_id.acc_number",
        store=True,
        readonly=True,
    )
    total_contribution = fields.Float(
        compute="_compute_total_contribution",
        store=True,
        readonly=True,
    )
    total_earnings = fields.Monetary(
        string="Total Earnings",
        readonly=True,
        currency_field="currency_id",
        related="contract_id.wage",
        store=True,
    )

    # Which EPF / ETF salary rule (Settings > Accounting > Jinasena) a journal item
    # comes from; payroll journal items carry the salary rule's name as their label.
    _PAYROLL_RULE_FIELDS = {
        "epf_employer": "epf_employer_rule_id",
        "epf_employee": "epf_employee_rule_id",
        "etf": "etf_rule_id",
    }
    payroll_contribution = fields.Selection(
        [
            ("epf_employer", "EPF employer"),
            ("epf_employee", "EPF employee"),
            ("etf", "ETF"),
        ],
        compute="_compute_payroll_contribution",
        search="_search_payroll_contribution",
        help="The configured EPF / ETF salary rule this journal item comes from.",
    )

    def _payroll_rule_name(self, kind):
        """Label of the company's configured salary rule of that kind, or False."""
        self.ensure_one()
        return self.company_id[self._PAYROLL_RULE_FIELDS[kind]].name or False

    @api.depends("name", "company_id")
    def _compute_payroll_contribution(self):
        for rec in self:
            rec.payroll_contribution = next(
                (
                    kind
                    for kind in self._PAYROLL_RULE_FIELDS
                    if rec.name and rec.name == rec._payroll_rule_name(kind)
                ),
                False,
            )

    def _search_payroll_contribution(self, operator, value):
        if operator not in ("=", "in"):
            raise NotImplementedError(operator)
        kinds = [value] if operator == "=" else list(value)
        domains = []
        for kind in kinds:
            fname = self._PAYROLL_RULE_FIELDS.get(kind)
            for company in self.env.companies if fname else ():
                rule = company[fname]
                if rule:
                    domains.append(
                        [("company_id", "=", company.id), ("name", "=", rule.name)]
                    )
        return expression.OR(domains) if domains else expression.FALSE_DOMAIN

    def _paired_epf_line(self, kind):
        """The other EPF line of the same employee (analytic) and date."""
        name = self._payroll_rule_name(kind)
        if not name or not self.distribution_analytic_account_ids:
            return self.browse()
        return self.search(
            [
                (
                    "distribution_analytic_account_ids",
                    "in",
                    self.distribution_analytic_account_ids.ids,
                ),
                ("name", "=", name),
                ("date", "=", self.date),
            ],
            limit=1,
        )

    @api.depends("distribution_analytic_account_ids", "journal_id", "name", "date")
    def _compute_employers_contribution(self):
        for rec in self:
            value = 0
            employer = rec._payroll_rule_name("epf_employer")
            employee = rec._payroll_rule_name("epf_employee")
            if employer and rec.name == employer:
                value = abs(rec.amount_currency or 0)
            elif employee and rec.name == employee:
                pair = rec._paired_epf_line("epf_employer")
                if pair:
                    value = abs(pair.amount_currency or 0)
            rec.employers_contribution = value

    @api.depends("distribution_analytic_account_ids", "journal_id", "name", "date")
    def _compute_members_contribution(self):
        for rec in self:
            value = 0
            employer = rec._payroll_rule_name("epf_employer")
            employee = rec._payroll_rule_name("epf_employee")
            if employee and rec.name == employee:
                value = abs(rec.amount_currency or 0)
            elif employer and rec.name == employer:
                pair = rec._paired_epf_line("epf_employee")
                if pair:
                    value = abs(pair.amount_currency or 0)
            rec.members_contribution = value

    @api.depends("members_contribution", "employers_contribution")
    def _compute_total_contribution(self):
        for rec in self:
            rec.total_contribution = (
                rec.members_contribution + rec.employers_contribution
            )

    @api.depends("purchase_order_id")
    def _compute_related_field_WVIs6(self):
        # CDB related target: purchase_order_id.order_line.indent_no
        # indent_no on purchase.order.line is BugFix-Purchase-owned,
        # loads AFTER Accounting - can't use related at setup time. Runtime
        # hasattr guard reads first order line's indent_no if available.
        for rec in self:
            value = False
            po = rec.purchase_order_id
            if po and po.order_line and "indent_no" in po.order_line._fields:
                first_line = po.order_line[:1]
                if first_line:
                    value = first_line.indent_no or False
            rec.related_field_WVIs6 = value

    def _compute_credit_limit_2(self):
        # CDB compute calls self._fix_repair_compute_credit_limit_2() which
        # is a Fix-repair-added method. Fix-repair loads AFTER Accounting,
        # so at Accounting-load time the method doesn't exist. Guard at
        # runtime with hasattr. If Fix-repair not installed, field stays 0.
        for rec in self:
            if hasattr(rec, "_fix_repair_compute_credit_limit_2"):
                rec._fix_repair_compute_credit_limit_2()
            else:
                rec.credit_limit_2 = 0

    related_field_zy8mz = fields.One2many(
        string="New Related Field (zy8mz)",
        related="purchase_order_id.order_line",
        readonly=True,
    )

    # Studio related fields product_id.product_variant_id(.product_variant_id / .display_name):
    # the first variant of the line product's template. As a compute that depends only on
    # searchable fields (the related path went through the non-searchable
    # product.product.product_variant_id, logged as "should be searchable" on every start).
    @api.depends(
        "product_id.product_tmpl_id.product_variant_ids",
        "product_id.product_tmpl_id.product_variant_ids.display_name",
    )
    def _compute_template_first_variant(self):
        for line in self:
            variant = line.product_id.product_tmpl_id.product_variant_id
            line.related_field_CQ41C = variant
            line.related_field_kbp8y = variant.display_name or False
