from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError


class EquipmentRequest(models.Model):
    _name = 'lab.equipment.request'
    _description = 'Equipment Purchase Request'
    _order = 'id desc'

    name = fields.Char(string='Request Reference', required=True)
    equipment_name = fields.Char(string='Equipment Name', required=True)
    quantity = fields.Integer(string='Quantity', required=True, default=1)
    unit_price = fields.Float(string='Unit Price', required=True, default=0.0)
    state = fields.Selection(
        selection=[
            ('draft', 'Draft'),
            ('submitted', 'Submitted'),
            ('approved', 'Approved'),
            ('rejected', 'Rejected'),
        ],
        string='Status',
        default='draft',
        required=True,
    )
    note = fields.Text(string='Note')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('state', 'draft') != 'draft':
                raise AccessError(
                    'Equipment requests must be created in Draft state.'
                )
            vals['state'] = 'draft'
        return super().create(vals_list)

    def write(self, vals):
        if 'state' in vals:
            raise AccessError(
                'You cannot change the request status directly. '
                'Use the approval workflow.'
            )

        for rec in self:
            if rec.state != 'draft':
                raise UserError(
                    'You cannot edit a request after it has been submitted.'
                )

        return super().write(vals)

    @api.constrains('quantity', 'unit_price')
    def _check_positive_values(self):
        for rec in self:
            if rec.quantity <= 0:
                raise UserError('Quantity must be greater than 0.')
            if rec.unit_price < 0:
                raise UserError('Unit price cannot be negative.')

    def _check_manager_permission(self, action_label):
        if not self.env.user.has_group(
            'lab_maintenance.group_equipment_approval_manager'
        ):
            raise AccessError(
                f'Only Equipment Approval Manager can {action_label}.'
            )

    def action_submit(self):
        for rec in self:
            if rec.state != 'draft':
                raise UserError('Only Draft requests can be submitted.')
            super(EquipmentRequest, rec).write({'state': 'submitted'})

    def action_approve(self):
        self._check_manager_permission('approve requests')
        for rec in self:
            if rec.state != 'submitted':
                raise UserError('Only Submitted requests can be approved.')
            super(EquipmentRequest, rec).write({'state': 'approved'})

    def action_reject(self):
        self._check_manager_permission('reject requests')
        for rec in self:
            if rec.state != 'submitted':
                raise UserError('Only Submitted requests can be rejected.')
            super(EquipmentRequest, rec).write({'state': 'rejected'})
