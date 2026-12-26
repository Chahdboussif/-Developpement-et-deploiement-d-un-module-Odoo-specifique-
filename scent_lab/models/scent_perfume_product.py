from odoo import fields, models


class ScentPerfume(models.Model):
    # Héritage : on ajoute un champ sans modifier le fichier du membre 1
    _inherit = 'scent.perfume'

    product_id = fields.Many2one(
        'product.template',
        string='Article lié',
        ondelete='restrict',
        help="Article Odoo (vente / stock) correspondant à ce parfum.",
    )
