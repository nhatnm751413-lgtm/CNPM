from odoo.exceptions import AccessError, UserError
from odoo.tests.common import TransactionCase, new_test_user


class TestApprovalWorkflow(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Request = cls.env['lab.equipment.request']
        cls.user_staff = new_test_user(
            cls.env,
            login='lab7_staff',
            groups='base.group_user,lab_maintenance.group_equipment_approval_user',
        )
        cls.user_manager = new_test_user(
            cls.env,
            login='lab7_manager',
            groups='base.group_user,lab_maintenance.group_equipment_approval_manager',
        )

    def test_valid_submit_and_approve_flow(self):
        req = self.Request.with_user(self.user_staff).create({
            'name': 'REQ-001',
            'equipment_name': 'Lab Laptop',
            'quantity': 2,
            'unit_price': 15000000,
        })
        self.assertEqual(req.state, 'draft')

        req.action_submit()
        self.assertEqual(req.state, 'submitted')

        req.with_user(self.user_manager).action_approve()
        self.assertEqual(req.state, 'approved')

    def test_valid_submit_and_reject_flow(self):
        req = self.Request.with_user(self.user_staff).create({
            'name': 'REQ-002',
            'equipment_name': 'Switch 24-port',
            'quantity': 1,
            'unit_price': 8000000,
        })
        req.action_submit()
        req.with_user(self.user_manager).action_reject()
        self.assertEqual(req.state, 'rejected')

    def test_staff_cannot_approve_or_reject_on_server(self):
        req = self.Request.with_user(self.user_staff).create({
            'name': 'REQ-003',
            'equipment_name': 'Monitor',
            'quantity': 2,
            'unit_price': 4000000,
        })
        req.action_submit()

        with self.assertRaises(AccessError):
            req.with_user(self.user_staff).action_approve()

        with self.assertRaises(AccessError):
            req.with_user(self.user_staff).action_reject()

    def test_invalid_state_transition_blocked(self):
        req = self.Request.with_user(self.user_staff).create({
            'name': 'REQ-004',
            'equipment_name': 'Keyboard',
            'quantity': 5,
            'unit_price': 500000,
        })
        with self.assertRaises(UserError):
            req.with_user(self.user_manager).action_approve()

    def test_cannot_create_request_with_approved_state(self):
        with self.assertRaises(AccessError):
            self.Request.with_user(self.user_staff).create({
                'name': 'REQ-005',
                'equipment_name': 'Lab Server',
                'quantity': 1,
                'unit_price': 20000000,
                'state': 'approved',
            })

    def test_cannot_change_state_directly(self):
        req = self.Request.with_user(self.user_staff).create({
            'name': 'REQ-006',
            'equipment_name': 'Printer',
            'quantity': 1,
            'unit_price': 3000000,
        })

        with self.assertRaises(AccessError):
            req.write({'state': 'approved'})

    def test_cannot_edit_request_after_submission(self):
        req = self.Request.with_user(self.user_staff).create({
            'name': 'REQ-007',
            'equipment_name': 'Projector',
            'quantity': 1,
            'unit_price': 10000000,
        })
        req.action_submit()

        with self.assertRaises(UserError):
            req.write({'note': 'Changed after submission'})

    def test_cannot_bypass_state_using_context(self):
        req = self.Request.with_user(
            self.user_staff
        ).with_context(default_state='approved').create({
            'name': 'REQ-008',
            'equipment_name': 'Laptop',
            'quantity': 1,
            'unit_price': 1000000,
        })

        self.assertEqual(req.state, 'draft')