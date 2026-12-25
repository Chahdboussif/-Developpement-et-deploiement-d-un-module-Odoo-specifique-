from odoo.exceptions import UserError
from odoo.tests import TransactionCase


class TestScentSession(TransactionCase):
    def setUp(self):
        super().setUp()
        self.perfume = self.env['scent.perfume'].create({
            'name': 'Parfum test séance',
            'reference': 'TEST-SESSION-001',
            'family': 'floral',
        })
        self.session = self.env['scent.session'].create({
            'name': 'Séance test',
            'perfume_id': self.perfume.id,
        })

    def test_defaults_and_relation(self):
        self.assertEqual(self.session.perfume_id, self.perfume)
        self.assertEqual(self.session.responsible_id, self.env.user)
        self.assertTrue(self.session.date)
        self.assertEqual(self.session.state, 'draft')

    def test_workflow(self):
        with self.assertRaises(UserError):
            self.session.action_done()
        self.session.action_start()
        self.assertEqual(self.session.state, 'in_progress')
        self.session.action_done()
        self.assertEqual(self.session.state, 'done')
        self.session.action_reset_draft()
        self.assertEqual(self.session.state, 'draft')
