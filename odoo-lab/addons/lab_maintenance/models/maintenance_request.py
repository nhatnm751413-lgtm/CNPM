from odoo import api, fields, models, _
from odoo.exceptions import AccessError, ValidationError


class MaintenanceRequest(models.Model):
    _name = 'lab.maintenance.request'
    _description = 'Equipment Maintenance Request'
    _order = 'request_date desc, id desc'

    name = fields.Char(
        string='Request Code',
        required=True,
        readonly=True,
        copy=False,
        index=True,
        default='New',
    )

    equipment_id = fields.Many2one(
        'lab.equipment',
        string='Equipment',
        required=True,
        ondelete='restrict',
        index=True,
        domain=[('active', '=', True)],
    )

    requester_id = fields.Many2one(
        'res.users',
        string='Requester',
        required=True,
        readonly=True,
        default=lambda self: self.env.user,
        ondelete='restrict',
        index=True,
        copy=False,
    )

    approver_id = fields.Many2one(
        'res.users',
        string='Approver',
        readonly=True,
        ondelete='restrict',
        copy=False,
    )

    reason = fields.Text(
        string='Maintenance Reason',
        required=True,
    )

    rejection_reason = fields.Text(
        string='Rejection Reason',
        readonly=True,
        copy=False,
    )

    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('submitted', 'Submitted'),
            ('approved', 'Approved'),
            ('rejected', 'Rejected'),
            ('in_progress', 'In Progress'),
            ('done', 'Done'),
        ],
        string='Status',
        required=True,
        default='draft',
        readonly=True,
        copy=False,
        index=True,
    )

    previous_equipment_state = fields.Selection(
        [
            ('available', 'Available'),
            ('in_use', 'In Use'),
        ],
        string='Previous Equipment Status',
        readonly=True,
        copy=False,
    )

    request_date = fields.Datetime(
        string='Request Date',
        required=True,
        readonly=True,
        default=fields.Datetime.now,
        copy=False,
    )

    submitted_date = fields.Datetime(
        string='Submitted Date',
        readonly=True,
        copy=False,
    )

    approval_date = fields.Datetime(
        string='Approval Date',
        readonly=True,
        copy=False,
    )

    rejection_date = fields.Datetime(
        string='Rejection Date',
        readonly=True,
        copy=False,
    )

    start_date = fields.Datetime(
        string='Start Date',
        readonly=True,
        copy=False,
    )

    completion_date = fields.Datetime(
        string='Completion Date',
        readonly=True,
        copy=False,
    )

    _unique_request_code = models.Constraint(
        'UNIQUE(name)',
        'Maintenance request code must be unique.',
    )

    _valid_reason = models.Constraint(
        "CHECK(reason IS NOT NULL AND "
        "reason ~ '[^[:space:]]')",
        'Maintenance reason cannot be empty.',
    )

    _unique_active_equipment = models.UniqueIndex(
        "(equipment_id) WHERE state IN "
        "('submitted', 'approved', 'in_progress')",
        'This equipment already has an active maintenance request.',
    )

    @api.constrains('reason')
    def _check_reason(self):
        for record in self:
            if not record.reason or not record.reason.strip():
                raise ValidationError(
                    _('Maintenance reason cannot be empty.')
                )

    @api.model_create_multi
    def create(self, vals_list):
        self._check_employee()
        self.check_access('create')

        protected_fields = {
            'approver_id',
            'rejection_reason',
            'previous_equipment_state',
            'submitted_date',
            'approval_date',
            'rejection_date',
            'start_date',
            'completion_date',
        }

        clean_vals_list = []

        allowed_fields = {
            'name',
            'equipment_id',
            'requester_id',
            'reason',
            'state',
            'request_date',
        } | protected_fields

        for original_vals in vals_list:
            vals = dict(original_vals)

            if set(vals) - allowed_fields:
                raise AccessError(
                    _('Unsupported fields cannot be set directly.')
                )

            if vals.get('state', 'draft') != 'draft':
                raise ValidationError(
                    _('New requests must be in Draft status.')
                )

            if vals.get('requester_id', self.env.uid) != self.env.uid:
                raise AccessError(
                    _('You cannot create a request for another user.')
                )

            if any(vals.get(field) for field in protected_fields):
                raise AccessError(
                    _('Workflow information cannot be set directly.')
                )

            reason = vals.get('reason', '')
            if not reason or not reason.strip():
                raise ValidationError(
                    _('Maintenance reason cannot be empty.')
                )

            equipment_id = vals.get('equipment_id')
            if not equipment_id:
                raise ValidationError(
                    _('Equipment is required.')
                )

            equipment = self.env['lab.equipment'].browse(equipment_id)
            equipment.check_access('read')

            if not equipment.exists() or not equipment.active:
                raise ValidationError(
                    _('Please select an active equipment.')
                )

            code = self.env['ir.sequence'].next_by_code(
                'lab.maintenance.request'
            )

            if not code:
                raise ValidationError(
                    _('Maintenance request sequence is not configured.')
                )

            vals.update({
                'name': code,
                'requester_id': self.env.uid,
                'state': 'draft',
                'request_date': fields.Datetime.now(),
                'reason': reason.strip(),
            })

            for field in protected_fields:
                vals[field] = False

            clean_vals_list.append(vals)

        return super().create(clean_vals_list)

    def write(self, vals):
        self._check_employee()
        self.check_access('write')

        allowed_fields = {
            'equipment_id',
            'reason',
        }

        if set(vals) - allowed_fields:
            raise AccessError(
                _('Workflow-managed fields cannot be modified directly.')
            )

        for record in self.sorted('id'):
            record._lock_request()

            if record.requester_id.id != self.env.uid:
                raise AccessError(
                    _('You can only edit your own requests.')
                )

            if record.state != 'draft':
                raise ValidationError(
                    _('Only Draft requests can be edited.')
                )

        if 'reason' in vals:
            if not vals['reason'] or not vals['reason'].strip():
                raise ValidationError(
                    _('Maintenance reason cannot be empty.')
                )

            vals = dict(vals)
            vals['reason'] = vals['reason'].strip()

        if 'equipment_id' in vals:
            equipment = self.env['lab.equipment'].browse(
                vals['equipment_id']
            )

            equipment.check_access('read')

            if not equipment.exists() or not equipment.active:
                raise ValidationError(
                    _('Please select an active equipment.')
                )

        return super().write(vals)

    def _check_employee(self):
        if not self.env.user.has_group(
            'lab_maintenance.group_maintenance_employee'
        ):
            raise AccessError(
                _('Only maintenance employees can perform this action.')
            )

    def _check_manager(self):
        if not self.env.user.has_group(
            'lab_maintenance.group_maintenance_manager'
        ):
            raise AccessError(
                _('Only maintenance managers can perform this action.')
            )

    def _check_requester(self):
        self.ensure_one()

        if self.requester_id.id != self.env.uid:
            raise AccessError(
                _('Only the requester can perform this action.')
            )

    def _check_state(self, expected_state):
        self.ensure_one()

        if self.state != expected_state:
            raise ValidationError(
                _('This action is not allowed in the current status.')
            )

    def _lock_request(self):
        self.ensure_one()
        self.check_access('write')

        self.flush_recordset()

        self.env.cr.execute(
            """
            SELECT id
            FROM lab_maintenance_request
            WHERE id = %s
            FOR UPDATE
            """,
            (self.id,),
        )

        if not self.env.cr.fetchone():
            raise ValidationError(
                _('Maintenance request no longer exists.')
            )

        self.invalidate_recordset()
        self.check_access('write')

    def _lock_equipment(self):
        self.ensure_one()

        equipment = self.equipment_id
        equipment._lock_maintenance_equipment()

        return equipment

        self.env.cr.execute(
            """
            SELECT id
            FROM lab_equipment
            WHERE id = %s
            FOR UPDATE
            """,
            (equipment.id,),
        )

        if not self.env.cr.fetchone():
            raise ValidationError(
                _('Equipment no longer exists.')
            )

        equipment.invalidate_recordset()
        equipment.check_access('write')

        return equipment

    def _workflow_write(self, vals):
        self.ensure_one()
        self.check_access('write')

        return super(MaintenanceRequest, self).write(vals)


    def action_submit(self):
        self.ensure_one()
        self._check_employee()
        self._lock_request()
        self._check_requester()
        self._check_state('draft')

        equipment = self._lock_equipment()

        if not equipment.active:
            raise ValidationError(
                _('Archived equipment cannot be submitted for maintenance.')
            )

        if equipment.state not in ('available', 'in_use'):
            raise ValidationError(
                _('Equipment is not eligible for maintenance.')
            )

        active_request = self.sudo().search_count([
            ('equipment_id', '=', equipment.id),
            ('id', '!=', self.id),
            ('state', 'in', [
                'submitted',
                'approved',
                'in_progress'
            ]),
        ])

        if active_request:
            raise ValidationError(
                _('This equipment already has an active maintenance request.')
            )

        equipment._touch_maintenance_revision()

        self._workflow_write({
            'state': 'submitted',
            'submitted_date': fields.Datetime.now(),
        })

        return True


    def action_approve(self):
        self.ensure_one()

        self._check_manager()
        self._lock_request()
        self._check_state('submitted')

        if self.requester_id.id == self.env.uid:
            raise AccessError(
                _('You cannot approve your own maintenance request.')
            )

        equipment = self._lock_equipment()

        if not equipment.active:
            raise ValidationError(
                _('Archived equipment cannot be approved.')
            )

        if equipment.state not in ('available', 'in_use'):
            raise ValidationError(
                _('Equipment is not eligible for maintenance.')
            )

        self._workflow_write({
            'state': 'approved',
            'approver_id': self.env.uid,
            'approval_date': fields.Datetime.now(),
        })

        return True

    def action_open_reject_wizard(self):
        self.ensure_one()
        self._check_manager()
        self.check_access('write')
        self._check_state('submitted')

        return {
            'type': 'ir.actions.act_window',
            'name': _('Reject Maintenance Request'),
            'res_model': 'lab.maintenance.reject.wizard',
            'view_mode': 'form',
            'view_id': self.env.ref(
                'lab_maintenance.view_maintenance_reject_wizard_form'
            ).id,
            'target': 'new',
            'context': {
                'default_request_id': self.id,
            },
        }

    def action_reject(self, reason=None):
        self.ensure_one()

        self._check_manager()
        self._lock_request()
        self._check_state('submitted')

        if not isinstance(reason, str) or not reason.strip():
            raise ValidationError(
                _('A rejection reason is required.')
            )

        self._workflow_write({
            'state': 'rejected',
            'rejection_reason': reason.strip(),
            'rejection_date': fields.Datetime.now(),
        })

        return True

    def action_start(self):
        self.ensure_one()

        self._check_manager()
        self._lock_request()
        self._check_state('approved')

        equipment = self._lock_equipment()

        if not equipment.active:
            raise ValidationError(
                _('Archived equipment cannot be maintained.')
            )

        if equipment.state not in ('available', 'in_use'):
            raise ValidationError(
                _('Equipment is not eligible for maintenance.')
            )

        previous_state = equipment.state

        self._workflow_write({
            'state': 'in_progress',
            'previous_equipment_state': previous_state,
            'start_date': fields.Datetime.now(),
        })

        equipment._maintenance_set_state('maintenance')

        return True

    def _check_employee(self):
        if not self.env.user.has_group(
            'lab_maintenance.group_maintenance_employee'
        ):
            raise AccessError(
                _('Only maintenance employees can perform this action.')
            )

    def action_done(self):
        self.ensure_one()

        self._check_manager()
        self._lock_request()
        self._check_state('in_progress')

        equipment = self._lock_equipment()

        if not equipment.active:
            raise ValidationError(
                _('Archived equipment cannot complete maintenance.')
            )

        if equipment.state != 'maintenance':
            raise ValidationError(
                _('Equipment is not currently under maintenance.')
            )

        if self.previous_equipment_state not in (
            'available',
            'in_use',
        ):
            raise ValidationError(
                _('Previous equipment status is invalid.')
            )

        equipment._maintenance_set_state(
            self.previous_equipment_state
        )

        self._workflow_write({
            'state': 'done',
            'completion_date': fields.Datetime.now(),
        })

        return True
    
    @api.ondelete(at_uninstall=False)
    def _unlink_except_maintenance_history(self):
        raise ValidationError(
            _('Maintenance request history cannot be deleted.')
        )
