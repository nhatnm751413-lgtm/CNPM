from odoo import fields, models, _
from odoo.exceptions import AccessError, ValidationError


class MaintenanceRejectWizard(models.TransientModel):
    _name = 'lab.maintenance.reject.wizard'
    _description = 'Maintenance Reject Wizard'

    request_id = fields.Many2one(
        'lab.maintenance.request',
        string='Maintenance Request',
        required=True,
        readonly=True,
        ondelete='cascade',
    )

    reason = fields.Text(
        string='Rejection Reason',
        required=True,
    )

    def action_confirm_reject(self):
        self.ensure_one()
        self.check_access('read')

        if not self.env.user.has_group(
            'lab_maintenance.group_maintenance_manager'
        ):
            raise AccessError(
                _('Only maintenance managers can reject requests.')
            )

        if not self.reason or not self.reason.strip():
            raise ValidationError(
                _('A rejection reason is required.')
            )

        request = self.request_id
        request.check_access('write')

        request.action_reject(self.reason.strip())

        return {
            'type': 'ir.actions.act_window_close',
        }
