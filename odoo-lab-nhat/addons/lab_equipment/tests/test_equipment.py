from odoo.exceptions import ValidationError
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestLabEquipment(TransactionCase):

    def setUp(self):
        super().setUp()
        self.category = self.env['lab.equipment.category'].create({'name': 'Test'})

    def test_total_value(self):
        eq = self.env['lab.equipment'].create({
            'name': 'Laptop', 'code': 'T-001',
            'category_id': self.category.id,
            'quantity': 3, 'unit_price': 12000000,
        })
        self.assertEqual(eq.total_value, 36000000)

    def test_zero_quantity_rejected(self):
        with self.assertRaises(ValidationError):
            self.env['lab.equipment'].create({
                'name': 'Bad', 'code': 'T-002',
                'category_id': self.category.id,
                'quantity': 0, 'unit_price': 100,
            })