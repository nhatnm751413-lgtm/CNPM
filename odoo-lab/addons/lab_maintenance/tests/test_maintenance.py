
from odoo.exceptions import AccessError, ValidationError
from odoo.tests.common import TransactionCase, new_test_user


class TestMaintenance(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()

        cls.employee = new_test_user(
            cls.env,
            login='maintenance_test_employee',
            groups='lab_maintenance.group_maintenance_employee'
        )

        cls.employee2 = new_test_user(
            cls.env,
            login='maintenance_test_employee2',
            groups='lab_maintenance.group_maintenance_employee'
        )

        cls.manager = new_test_user(
            cls.env,
            login='maintenance_test_manager',
            groups='lab_maintenance.group_maintenance_manager'
        )

        cls.portal = new_test_user(
            cls.env,
            login='maintenance_test_portal',
            groups='base.group_portal'
        )

        cls.category = cls.env['lab.equipment.category'].create({
            'name': 'Maintenance Test Category'
        })

        cls.equipment = cls.env['lab.equipment'].create({
            'name': 'Maintenance Test Laptop',
            'code': 'MAINT-TEST-001',
            'category_id': cls.category.id,
            'quantity': 2,
            'unit_price': 10000000,
            'state': 'available'
        })

        cls.Request = cls.env['lab.maintenance.request']

    def _create_request(self, user=None):
        return self.Request.with_user(
            user or self.employee
        ).create({
            'equipment_id': self.equipment.id,
            'reason': 'Automated maintenance test'
        })

    def _submit_request(self):
        request = self._create_request()
        request.action_submit()
        return request

    def test_01_create_request(self):
        request = self._create_request()

        self.assertTrue(request.name.startswith('MR-'))
        self.assertEqual(request.state, 'draft')
        self.assertEqual(request.requester_id, self.employee)

    def test_02_complete_workflow(self):
        request = self._submit_request()
        self.assertEqual(request.state, 'submitted')

        request = request.with_user(self.manager)

        request.action_approve()
        self.assertEqual(request.state, 'approved')
        self.assertEqual(request.approver_id, self.manager)
        self.assertTrue(request.approval_date)

        request.action_start()
        self.assertEqual(request.state, 'in_progress')
        self.assertEqual(self.equipment.state, 'maintenance')

        request.action_done()
        self.assertEqual(request.state, 'done')
        self.assertEqual(self.equipment.state, 'available')
        self.assertTrue(request.completion_date)

    def test_03_restore_in_use(self):
        self.equipment.write({'state': 'in_use'})

        request = self._submit_request().with_user(self.manager)

        request.action_approve()
        request.action_start()

        self.assertEqual(
            request.previous_equipment_state,
            'in_use'
        )

        request.action_done()

        self.assertEqual(self.equipment.state, 'in_use')

    def test_04_reject_request(self):
        request = self._submit_request().with_user(self.manager)

        with self.assertRaises(ValidationError):
            request.action_reject('')

        request.action_reject('Maintenance is not required.')

        self.assertEqual(request.state, 'rejected')
        self.assertEqual(
            request.rejection_reason,
            'Maintenance is not required.'
        )
        self.assertTrue(request.rejection_date)
        self.assertEqual(self.equipment.state, 'available')

    def test_05_prevent_self_approval(self):
        request = self._create_request(self.manager)
        request.action_submit()

        with self.assertRaises(AccessError):
            request.action_approve()

    def test_06_employee_cannot_approve(self):
        request = self._submit_request()

        with self.assertRaises(AccessError):
            request.action_approve()

    def test_07_portal_cannot_read(self):
        request = self._create_request()

        with self.assertRaises(AccessError):
            request.with_user(self.portal).read(['name'])

    def test_08_duplicate_active_request(self):
        first = self._submit_request()
        second = self._create_request()

        self.assertEqual(first.state, 'submitted')

        with self.assertRaises(ValidationError):
            second.action_submit()

    def test_09_prevent_direct_state_write(self):
        request = self._create_request()

        with self.assertRaises(AccessError):
            request.write({'state': 'approved'})

    def test_10_prevent_delete(self):
        request = self._create_request()

        with self.assertRaises(AccessError):
            request.unlink()

        with self.assertRaises(AccessError):
            request.with_user(self.manager).unlink()

    def test_11_prevent_direct_maintenance(self):
        equipment = self.equipment.with_user(self.employee)

        with self.assertRaises(ValidationError):
            equipment.action_maintenance()

        with self.assertRaises(ValidationError):
            equipment.write({'state': 'maintenance'})

    def test_12_employee_cannot_read_other_request(self):
        request = self._create_request()

        with self.assertRaises(AccessError):
            request.with_user(self.employee2).read(['name'])

        result = self.Request.with_user(self.manager).search([
            ('id', '=', request.id)
        ])

        self.assertEqual(result.id, request.id)
