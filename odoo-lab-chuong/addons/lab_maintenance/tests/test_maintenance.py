from odoo.exceptions import AccessError, UserError
from odoo.tests.common import TransactionCase


class TestLabMaintenance(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cat_model = cls.env["lab.equipment"]._fields["category_id"].comodel_name
        cls.category = cls.env[cat_model].search([], limit=1) or cls.env[cat_model].create({"name": "Test Category"})
        cls.equipment = cls.env["lab.equipment"].create({
            "name": "Test Equipment",
            "category_id": cls.category.id,
        })
        cls.user = cls.env["res.users"].create({
            "name": "Normal User",
            "login": "normal_mnt_user",
            "group_ids": [(6, 0, [cls.env.ref("base.group_user").id])],
        })
        cls.manager = cls.env["res.users"].create({
            "name": "Manager User",
            "login": "manager_mnt_user",
            "group_ids": [(6, 0, [
                cls.env.ref("base.group_user").id,
                cls.env.ref("lab_maintenance.group_maintenance_manager").id,
            ])],
        })

    def test_sequence_and_approve_flow(self):
        req = self.env["lab.maintenance.request"].with_user(self.user).create({
            "equipment_id": self.equipment.id,
            "description": "Battery issue",
        })
        self.assertTrue(req.name.startswith("MNT/"))
        req.action_submit()
        req.with_user(self.manager).action_approve()
        req.with_user(self.manager).action_done()
        self.assertEqual(req.state, "done")

    def test_user_cannot_approve(self):
        req = self.env["lab.maintenance.request"].with_user(self.user).create({
            "equipment_id": self.equipment.id,
            "description": "Screen flicker",
        })
        req.action_submit()
        with self.assertRaises(AccessError):
            req.with_user(self.user).action_approve()

    def test_reject_requires_reason(self):
        req = self.env["lab.maintenance.request"].with_user(self.user).create({
            "equipment_id": self.equipment.id,
            "description": "Keyboard broken",
        })
        req.action_submit()
        with self.assertRaises(UserError):
            req.with_user(self.manager).action_reject()
        req.with_user(self.manager).write({"rejection_reason": "Out of warranty"})
        req.with_user(self.manager).action_reject()
        self.assertEqual(req.state, "rejected")
