from odoo import models, fields, api
from odoo.exceptions import ValidationError


class ScentPerfume(models.Model):
    _name = 'scent.perfume'
    _description = 'Parfum'
    _order = 'name'

    name = fields.Char(string='Nom', required=True)
    reference = fields.Char(string='Référence', required=True, copy=False)
    family = fields.Selection([
        ('floral', 'Floral'),
        ('woody', 'Boisé'),
        ('oriental', 'Oriental'),
        ('fresh', 'Frais / Hespéridé'),
        ('fougere', 'Fougère'),
        ('chypre', 'Chypré'),
        ('gourmand', 'Gourmand'),
    ], string='Famille olfactive', required=True)
    description = fields.Text(string='Description')
    active = fields.Boolean(default=True)
    state = fields.Selection([
        ('draft', 'Brouillon'),
        ('testing', 'En test'),
        ('validated', 'Validé'),
        ('to_improve', 'À améliorer'),
        ('rejected', 'Rejeté'),
    ], string='État', default='draft', required=True, copy=False)

    _reference_unique = models.Constraint(
        'UNIQUE(reference)',
        'La référence du parfum doit être unique.',
    )

    @api.constrains('reference')
    def _check_reference(self):
        for rec in self:
            if rec.reference and not rec.reference.strip():
                raise ValidationError("La référence ne peut pas être vide.")

    def action_start_test(self):
        self.write({'state': 'testing'})

    def action_validate(self):
        self.write({'state': 'validated'})

    def action_improve(self):
        self.write({'state': 'to_improve'})

    def action_reject(self):
        self.write({'state': 'rejected'})

    def action_reset_draft(self):
        self.write({'state': 'draft'})