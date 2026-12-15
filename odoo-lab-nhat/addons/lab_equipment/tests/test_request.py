from odoo.exceptions import AccessError, UserError
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestLabEquipmentRequest(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        Users = cls.env['res.users'].with_context(no_reset_password=True)
        base_group = cls.env.ref('base.group_user')
        manager_group = cls.env.ref('lab_equipment.group_lab_manager')
        cls.requester = Users.create({
            'name': 'Nhan vien test', 'login': 'nv_test_lab', 'email': 'nv_test@lab.local',
            'group_ids': [(6, 0, [base_group.id])],
        })
        cls.manager = Users.create({
            'name': 'Quan ly test', 'login': 'ql_test_lab', 'email': 'ql_test@lab.local',
            'group_ids': [(6, 0, [base_group.id, manager_group.id])],
        })
        cls.category = cls.env['lab.equipment.category'].create({'name': 'Test workflow'})

    def _new_request(self, user=None):
        return self.env['lab.equipment.request'].with_user(user or self.requester).create({
            'name': 'Mua chuot',
            'category_id': self.category.id,
            'quantity': 2,
            'unit_price': 100000,
        })

    def test_total_amount(self):
        req = self._new_request()
        self.assertEqual(req.total_amount, 200000)

    def test_full_approval_flow(self):
        req = self._new_request()
        req.with_user(self.requester).action_submit()
        self.assertEqual(req.state, 'submitted')
        req.with_user(self.manager).action_approve()
        self.assertEqual(req.state, 'approved')
        self.assertEqual(req.approver_id, self.manager)

    def test_requester_cannot_approve(self):
        req = self._new_request()
        req.with_user(self.requester).action_submit()
        with self.assertRaises(AccessError):
            req.with_user(self.requester).action_approve()

    def test_cannot_submit_twice(self):
        req = self._new_request()
        req.with_user(self.requester).action_submit()
        with self.assertRaises(UserError):
            req.with_user(self.requester).action_submit()

    def test_reject_requires_reason(self):
        req = self._new_request()
        req.with_user(self.requester).action_submit()
        with self.assertRaises(UserError):
            req.with_user(self.manager).action_reject()
        req.with_user(self.manager).write({'rejection_reason': 'Ngoài ngân sách'})
        req.with_user(self.manager).action_reject()
        self.assertEqual(req.state, 'rejected')

    def test_submitted_request_cannot_be_edited(self):
        req = self._new_request()
        req.with_user(self.requester).action_submit()
        with self.assertRaises(UserError):
            req.with_user(self.requester).write({'quantity': 5})

    def test_reset_draft_after_reject(self):
        req = self._new_request()
        req.with_user(self.requester).action_submit()
        req.with_user(self.manager).write({'rejection_reason': 'Thiếu thông tin'})
        req.with_user(self.manager).action_reject()
        req.with_user(self.requester).action_reset_draft()
        self.assertEqual(req.state, 'draft')

    def test_direct_state_write_blocked(self):
        req = self._new_request()
        with self.assertRaises(AccessError):
            req.with_user(self.requester).write({
                'state': 'approved',
            })
        self.assertEqual(req.state, 'draft')

    def test_direct_approver_write_blocked(self):
        req = self._new_request()
        with self.assertRaises(AccessError):
            req.with_user(self.requester).write({
                'approver_id': self.requester.id,
            })
        self.assertFalse(req.approver_id)