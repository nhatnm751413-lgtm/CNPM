
from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError

PROTECTED_FIELDS = {
    'name', 'category_id', 'quantity',
    'unit_price', 'reason', 'currency_id'
}

WORKFLOW_FIELDS = {
    'state', 'requester_id',
    'approver_id', 'approval_date'
}


class LabEquipmentRequest(models.Model):
    _name = 'lab.equipment.request'
    _description = 'Yêu cầu mua thiết bị'
    _order = 'id desc'

    name = fields.Char(
        string='Nội dung yêu cầu', required=True
    )

    requester_id = fields.Many2one(
        'res.users', string='Người yêu cầu',
        required=True,
        default=lambda self: self.env.user,
        readonly=True, copy=False,
    )

    category_id = fields.Many2one(
        'lab.equipment.category',
        string='Nhóm thiết bị', required=True,
    )

    quantity = fields.Float(
        string='Số lượng', default=1.0, required=True
    )

    unit_price = fields.Monetary(
        string='Đơn giá', currency_field='currency_id'
    )

    currency_id = fields.Many2one(
        'res.currency',
        default=lambda self: self.env.ref('base.VND'),
        readonly=True,
    )

    total_amount = fields.Monetary(
        string='Tổng tiền',
        compute='_compute_total_amount',
        store=True, currency_field='currency_id',
    )

    reason = fields.Text(string='Lý do')

    state = fields.Selection([
        ('draft', 'Nháp'),
        ('submitted', 'Chờ duyệt'),
        ('approved', 'Đã duyệt'),
        ('rejected', 'Từ chối'),
    ], string='Trạng thái', default='draft',
        required=True, copy=False)

    approver_id = fields.Many2one(
        'res.users', string='Người duyệt',
        readonly=True, copy=False,
    )

    approval_date = fields.Datetime(
        string='Ngày duyệt', readonly=True, copy=False
    )

    rejection_reason = fields.Text(
        string='Lý do từ chối', copy=False
    )

    _quantity_positive = models.Constraint(
        'CHECK(quantity > 0)',
        'Số lượng phải lớn hơn 0.'
    )

    _price_not_negative = models.Constraint(
        'CHECK(unit_price >= 0)',
        'Đơn giá không được âm.'
    )

    @api.depends('quantity', 'unit_price')
    def _compute_total_amount(self):
        for rec in self:
            rec.total_amount = rec.quantity * rec.unit_price

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            vals.update({
                'state': 'draft',
                'requester_id': self.env.user.id,
                'approver_id': False,
                'approval_date': False,
                'rejection_reason': False,
            })
        return super().create(vals_list)

    def _check_manager(self):
        if not self.env.user.has_group(
            'lab_equipment.group_lab_manager'
        ):
            raise AccessError(
                'Chỉ quản lý thiết bị mới được duyệt hoặc từ chối yêu cầu.'
            )

    def write(self, vals):
        if WORKFLOW_FIELDS & vals.keys():
            raise AccessError(
                'Không được thay đổi trực tiếp thông tin phê duyệt.'
            )

        if PROTECTED_FIELDS & vals.keys():
            if any(rec.state != 'draft' for rec in self):
                raise UserError(
                    'Yêu cầu đã gửi duyệt không được sửa nội dung.'
                )

        if 'rejection_reason' in vals:
            self._check_manager()
            if any(rec.state != 'submitted' for rec in self):
                raise UserError(
                    'Chỉ được nhập lý do khi yêu cầu đang chờ duyệt.'
                )

        return super().write(vals)

    def action_submit(self):
        self.check_access('write')

        for rec in self:
            if rec.requester_id != self.env.user:
                raise AccessError(
                    'Chỉ người tạo yêu cầu mới được gửi duyệt.'
                )
            if rec.state != 'draft':
                raise UserError(
                    'Chỉ yêu cầu ở trạng thái Nháp mới được gửi duyệt.'
                )

        return super().write({'state': 'submitted'})

    def action_approve(self):
        self.check_access('write')
        self._check_manager()

        for rec in self:
            if rec.state != 'submitted':
                raise UserError(
                    'Chỉ yêu cầu Chờ duyệt mới được duyệt.'
                )
            if rec.requester_id == self.env.user:
                raise UserError(
                    'Không được tự duyệt yêu cầu của chính mình.'
                )

        return super().write({
            'state': 'approved',
            'approver_id': self.env.user.id,
            'approval_date': fields.Datetime.now(),
            'rejection_reason': False,
        })

    def action_reject(self):
        self.check_access('write')
        self._check_manager()

        for rec in self:
            if rec.state != 'submitted':
                raise UserError(
                    'Chỉ yêu cầu Chờ duyệt mới được từ chối.'
                )
            if not rec.rejection_reason:
                raise UserError(
                    'Phải nhập lý do từ chối trước khi từ chối.'
                )
            if rec.requester_id == self.env.user:
                raise UserError(
                    'Không được tự từ chối yêu cầu của chính mình.'
                )

        return super().write({
            'state': 'rejected',
            'approver_id': self.env.user.id,
            'approval_date': fields.Datetime.now(),
        })

    def action_reset_draft(self):
        self.check_access('write')

        for rec in self:
            if rec.requester_id != self.env.user:
                raise AccessError(
                    'Chỉ người tạo yêu cầu mới được soạn lại.'
                )
            if rec.state != 'rejected':
                raise UserError(
                    'Chỉ yêu cầu Từ chối mới được soạn lại.'
                )

        return super().write({
            'state': 'draft',
            'rejection_reason': False,
            'approver_id': False,
            'approval_date': False,
        })
