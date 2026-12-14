from odoo import fields, models


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    internal_project_code = fields.Char(string='Mã dự án nội bộ', copy=False)