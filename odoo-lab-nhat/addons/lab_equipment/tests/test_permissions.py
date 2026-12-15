from odoo.exceptions import AccessError
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestPermissions(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        Users = cls.env['res.users'].with_context(no_reset_password=True)
        cls.internal = Users.create({
            'name': 'NV Quyen Test', 'login': 'nv_quyen_test', 'email': 'nv_quyen@lab.local',
            'group_ids': [(6, 0, [cls.env.ref('base.group_user').id])],
        })
        cls.internal_other = Users.create({
            'name': 'NV Khac Test', 'login': 'nv_khac_test', 'email': 'nv_khac@lab.local',
            'group_ids': [(6, 0, [cls.env.ref('base.group_user').id])],
        })
        cls.portal = Users.create({
            'name': 'Portal Quyen Test', 'login': 'pt_quyen_test', 'email': 'pt_quyen@lab.local',
            'group_ids': [(6, 0, [cls.env.ref('base.group_portal').id])],
        })
        cls.category = cls.env['lab.equipment.category'].create({'name': 'Quyen'})
        cls.equipment = cls.env['lab.equipment'].create({
            'name': 'Thiet bi quyen', 'code': 'Q-001', 'category_id': cls.category.id,
            'quantity': 1, 'unit_price': 10,
        })

    def test_internal_user_cannot_delete_equipment(self):
        with self.assertRaises(AccessError):
            self.equipment.with_user(self.internal).unlink()

    def test_internal_user_can_read_equipment(self):
        count = self.env['lab.equipment'].with_user(self.internal).search_count([])
        self.assertGreaterEqual(count, 1)

    def test_portal_user_cannot_read_equipment(self):
        with self.assertRaises(AccessError):
            self.env['lab.equipment'].with_user(self.portal).search_count([])

    def test_portal_user_cannot_create_equipment(self):
        with self.assertRaises(AccessError):
            self.env['lab.equipment'].with_user(self.portal).create({
                'name': 'Portal', 'code': 'Q-PT', 'category_id': self.category.id,
                'quantity': 1, 'unit_price': 10,
            })

    def test_internal_user_sees_only_own_request(self):
        Request = self.env['lab.equipment.request']
        Request.with_user(self.internal).create({
            'name': 'Yeu cau cua NV', 'category_id': self.category.id,
            'quantity': 1, 'unit_price': 10,
        })
        other = Request.with_user(self.internal_other).create({
            'name': 'Yeu cau cua NV khac', 'category_id': self.category.id,
            'quantity': 1, 'unit_price': 10,
        })
        visible = Request.with_user(self.internal).search([])
        self.assertNotIn(other.id, visible.ids)