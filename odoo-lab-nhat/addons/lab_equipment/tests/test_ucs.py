from odoo.exceptions import ValidationError
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestUAT(TransactionCase):

    def setUp(self):
        super().setUp()
        self.cat = self.env['lab.equipment.category'].create({'name': 'UAT'})

    def _eq(self, **kw):
        vals = {'name': 'UAT', 'code': 'UAT-001', 'category_id': self.cat.id,
                'quantity': 1, 'unit_price': 100}
        vals.update(kw)
        return self.env['lab.equipment'].create(vals)

    def test_EQ_T04_zero_quantity(self):
        with self.assertRaises(ValidationError), self.cr.savepoint():
            self._eq(quantity=0)

    def test_EQ_T05_negative_price(self):
        with self.assertRaises(ValidationError), self.cr.savepoint():
            self._eq(unit_price=-1)

    def test_EQ_T06_duplicate_code(self):
        self._eq(code='UAT-002')
        with self.assertRaises(Exception), self.cr.savepoint():
            self._eq(code='UAT-002')