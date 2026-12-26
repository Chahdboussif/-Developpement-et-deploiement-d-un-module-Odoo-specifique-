from odoo.exceptions import AccessError
from odoo.tests import TransactionCase, new_test_user, tagged


@tagged('post_install', '-at_install')
class TestScentLabIntegration(TransactionCase):

    def setUp(self):
        super().setUp()
        self.perfume = self.env['scent.perfume'].create(
            {'name': 'Test', 'reference': 'TST-001', 'family': 'floral'})
        self.session = self.env['scent.session'].create(
            {'name': 'Séance test', 'perfume_id': self.perfume.id})
        self.evaluation = self.env['scent.evaluation'].create(
            {'session_id': self.session.id,
             'intensity': 4, 'longevity': 3, 'balance': 5})

    def test_parcours_complet(self):
        self.assertEqual(self.evaluation.session_id.perfume_id, self.perfume)
        self.assertEqual(self.evaluation.average, 4.0)
        self.assertEqual(self.evaluation.decision, 'validated')

    def test_lien_article(self):
        product = self.env['product.template'].create({'name': 'Flacon test'})
        self.perfume.product_id = product
        self.assertEqual(self.perfume.product_id, product)

    def test_rapport_contient_les_donnees(self):
        html, _type = self.env['ir.actions.report']._render_qweb_html(
            'scent_lab.report_scent_evaluation', self.evaluation.ids)
        self.assertIn('TST-001', html.decode())

    def test_utilisateur_ne_supprime_pas(self):
        user = new_test_user(self.env, login='scent_user',
                             groups='scent_lab.group_scent_user')
        with self.assertRaises(AccessError):
            self.evaluation.with_user(user).unlink()

    def test_employe_sans_groupe_n_a_pas_acces(self):
        user = new_test_user(self.env, login='autre', groups='base.group_user')
        with self.assertRaises(AccessError):
            self.perfume.with_user(user).check_access('read')
