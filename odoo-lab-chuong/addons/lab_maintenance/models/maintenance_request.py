from odoo import _, api, fields, models
from odoo.exceptions import AccessError, UserError


class LabMaintenanceRequest(models.Model):
    _name = "lab.maintenance.request"
    _description = "Lab Maintenance Request"
    _order = "id desc"

    name = fields.Char(string="Code", required=True, copy=False, readonly=True, default="New")
    equipment_id = fields.Many2one("lab.equipment", string="Equipment", required=True)
    description = fields.Text(string="Issue Description", required=True)
    requested_by = fields.Many2one("res.users", string="Requested By", default=lambda self: self.env.user, readonly=True)
    state = fields.Selection(
        [
            ("draft", "Draft"),
            ("submitted", "Submitted"),
            ("approved", "Approved"),
            ("rejected", "Rejected"),
            ("done", "Done"),
        ],
        default="draft",
        required=True,
    )
    rejection_reason = fields.Text(string="Rejection Reason")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("name", "New") == "New":
                vals["name"] = self.env["ir.sequence"].next_by_code("lab.maintenance.request") or "New"
        return super().create(vals_list)

    def _check_manager(self):
        if not self.env.user.has_group("lab_maintenance.group_maintenance_manager"):
            raise AccessError(_("Only Maintenance Managers can perform this action."))

    def action_submit(self):
        for rec in self:
            if rec.state != "draft":
                raise UserError(_("Only draft requests can be submitted."))
            rec.state = "submitted"

    def action_approve(self):
        self._check_manager()
        for rec in self:
            if rec.state != "submitted":
                raise UserError(_("Only submitted requests can be approved."))
            rec.state = "approved"

    def action_reject(self):
        self._check_manager()
        for rec in self:
            if rec.state != "submitted":
                raise UserError(_("Only submitted requests can be rejected."))
            if not rec.rejection_reason:
                raise UserError(_("Please enter a rejection reason."))
            rec.state = "rejected"

    def action_done(self):
        self._check_manager()
        for rec in self:
            if rec.state != "approved":
                raise UserError(_("Only approved requests can be marked as done."))
            rec.state = "done"

    def action_reset_draft(self):
        for rec in self:
            if rec.state != "rejected":
                raise UserError(_("Only rejected requests can be reset to draft."))
            rec.state = "draft"