from odoo import api, fields, models
from odoo.exceptions import ValidationError


class LabEquipmentCategory(models.Model):
    _name = 'lab.equipment.category'
    _description = 'Nhóm thiết bị'

    name = fields.Char(required=True)
    equipment_ids = fields.One2many('lab.equipment', 'category_id')


class LabEquipment(models.Model):
    _name = 'lab.equipment'
    _description = 'Thiết bị'

    name = fields.Char(string='Tên thiết bị', required=True)
    code = fields.Char(string='Mã thiết bị', required=True)
    category_id = fields.Many2one(
        'lab.equipment.category', string='Nhóm', required=True, ondelete='restrict'
    )
    purchase_date = fields.Date(string='Ngày mua')
    quantity = fields.Float(string='Số lượng', default=1.0)
    currency_id = fields.Many2one(
        'res.currency', default=lambda self: self.env.ref('base.VND'), readonly=True
    )
    unit_price = fields.Monetary(string='Đơn giá', currency_field='currency_id')
    total_value = fields.Monetary(
        string='Tổng giá trị', compute='_compute_total_value',
        store=True, currency_field='currency_id'
    )
    state = fields.Selection([
        ('available', 'Available'),
        ('in_use', 'In Use'),
        ('maintenance', 'Maintenance'),
    ], string='Trạng thái', default='available')
    active = fields.Boolean(default=True)

    _code_unique = models.Constraint('UNIQUE(code)', 'Mã thiết bị đã tồn tại.')

    @api.depends('quantity', 'unit_price')
    def _compute_total_value(self):
        for rec in self:
            rec.total_value = rec.quantity * rec.unit_price

    @api.constrains('quantity', 'unit_price')
    def _check_values(self):
        for rec in self:
            if rec.quantity <= 0:
                raise ValidationError('Số lượng phải lớn hơn 0.')
            if rec.unit_price < 0:
                raise ValidationError('Đơn giá không được âm.')