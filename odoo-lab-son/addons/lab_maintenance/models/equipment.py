from odoo import api, fields, models, _
from odoo.exceptions import AccessError, ValidationError


class Equipment(models.Model):
    _inherit = 'lab.equipment'

    maintenance_request_ids = fields.One2many(
        'lab.maintenance.request',
        'equipment_id',
        string='Maintenance History',
        groups='lab_maintenance.group_maintenance_employee',
    )

    maintenance_request_count = fields.Integer(
        string='Maintenance Requests',
        compute='_compute_maintenance_request_count',
        compute_sudo=False,
        groups='lab_maintenance.group_maintenance_employee',
    )

    maintenance_revision = fields.Integer(
        string='Maintenance Revision',
        default=0,
        readonly=True,
        copy=False,
    )

    @api.depends('maintenance_request_ids')
    @api.depends_context('uid')
    def _compute_maintenance_request_count(self):
        for record in self:
            record.maintenance_request_count = len(
                record.maintenance_request_ids
            )

    def _lock_maintenance_equipment(self):
        self.ensure_one()
        self.check_access('write')
        self.flush_recordset()

        self.env.cr.execute(
            """
            SELECT id
            FROM lab_equipment
            WHERE id = %s
            FOR UPDATE
            """,
            (self.id,),
        )

        if not self.env.cr.fetchone():
            raise ValidationError(
                _('Equipment no longer exists.')
            )

        self.invalidate_recordset()
        self.check_access('write')


    def _touch_maintenance_revision(self):
        self.ensure_one()
        self.check_access('write')

        self._lock_maintenance_equipment()

        revision = self.maintenance_revision + 1

        result = super(Equipment, self).write({
            'maintenance_revision': revision,
        })

        self.flush_recordset(['maintenance_revision'])

        return result


    def _has_active_maintenance(self):
        self.ensure_one()

        return bool(
            self.env['lab.maintenance.request']
            .sudo()
            .search_count([
                ('equipment_id', '=', self.id),
                ('state', 'in', [
                    'submitted',
                    'approved',
                    'in_progress',
                ]),
            ])
        )



    @api.model_create_multi
    def create(self, vals_list):
        clean_vals_list = []

        context = dict(self.env.context)
        context.pop('default_maintenance_request_ids', None)
        context.pop('default_maintenance_revision', None)

        default_state = self.default_get(
            ['state']
        ).get('state', 'available')

        for original_vals in vals_list:
            vals = dict(original_vals)

            if 'maintenance_request_ids' in vals:
                raise AccessError(
                    _('Maintenance history cannot be set directly.')
                )

            if 'maintenance_revision' in vals:
                raise AccessError(
                    _('Maintenance revision cannot be set directly.')
                )

            state = vals.get('state', default_state)

            if state not in ('available', 'in_use'):
                raise ValidationError(
                    _('Equipment cannot be created directly in Maintenance status.')
                )

            vals['state'] = state
            vals['maintenance_revision'] = 0

            clean_vals_list.append(vals)

        return super(
            Equipment, self.with_context(context)
        ).create(clean_vals_list)


    def write(self, vals):
        self.check_access('write')

        if 'maintenance_request_ids' in vals:
            raise AccessError(
                _('Maintenance history cannot be modified directly.')
            )

        if 'maintenance_revision' in vals:
            raise AccessError(
                _('Maintenance revision cannot be modified directly.')
            )

        protected_fields = {'state', 'active', 'quantity'}

        if protected_fields.intersection(vals):
            for record in self.sorted('id'):
                record._lock_maintenance_equipment()

                if 'state' in vals:
                    new_state = vals['state']

                    if new_state != record.state:
                        if new_state == 'maintenance':
                            raise ValidationError(
                                _('Use an approved maintenance '
                                  'request to start maintenance.')
                            )

                        if record.state == 'maintenance':
                            raise ValidationError(
                                _('Maintenance must be completed '
                                  'through the maintenance workflow.')
                            )


                if 'active' in vals and not vals['active']:
                    if record.state == 'maintenance' or record._has_active_maintenance():
                        raise ValidationError(
                            _('Equipment with active maintenance cannot be archived.')
                        )

                if 'quantity' in vals:
                    if vals['quantity'] != record.quantity:
                        if (
                            record.state == 'maintenance'
                            or record._has_active_maintenance()
                        ):
                            raise ValidationError(
                                _('Equipment quantity cannot be '
                                  'changed during active maintenance.')
                            )

        return super().write(vals)

    def action_maintenance(self):
        self.check_access('write')

        raise ValidationError(
            _('Create a maintenance request and obtain '
              'manager approval before starting maintenance.')
        )

    def _maintenance_set_state(self, new_state):
        self.ensure_one()
        self.check_access('write')

        if not self.env.user.has_group(
            'lab_maintenance.group_maintenance_manager'
        ):
            raise AccessError(
                _('Only maintenance managers can '
                  'synchronize equipment status.')
            )

        self._lock_maintenance_equipment()

        if not self.active:
            raise ValidationError(
                _('Archived equipment cannot be maintained.')
            )

        request = self.env[
            'lab.maintenance.request'
        ].search([
            ('equipment_id', '=', self.id),
            ('state', '=', 'in_progress'),
        ], limit=1)

        if not request:
            raise ValidationError(
                _('An in-progress maintenance request is required.')
            )

        if new_state == 'maintenance':
            if self.state not in ('available', 'in_use'):
                raise ValidationError(
                    _('Equipment is not eligible for maintenance.')
                )

            if request.previous_equipment_state != self.state:
                raise ValidationError(
                    _('Previous equipment status does not match.')
                )

        elif new_state in ('available', 'in_use'):
            if self.state != 'maintenance':
                raise ValidationError(
                    _('Equipment is not under maintenance.')
                )

            if new_state != request.previous_equipment_state:
                raise ValidationError(
                    _('Equipment must return to its previous status.')
                )

        else:
            raise ValidationError(
                _('Invalid equipment status.')
            )

        return super(Equipment, self).write({
            'state': new_state,
        })
