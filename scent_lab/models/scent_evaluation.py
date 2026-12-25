from odoo import models, fields, api


class ScentEvaluation(models.Model):
    _name = 'scent.evaluation'
    _description = 'Évaluation olfactive'

    session_id = fields.Many2one('scent.session', string='Séance',
                                 required=True, ondelete='cascade')
    evaluator_id = fields.Many2one('res.users', string='Évaluateur',
                                   required=True,
                                   default=lambda self: self.env.user)
    intensity = fields.Integer(string='Intensité (1-5)', default=3)
    longevity = fields.Integer(string='Longévité (1-5)', default=3)
    balance = fields.Integer(string='Équilibre (1-5)', default=3)
    comment = fields.Text(string='Commentaire')

    average = fields.Float(string='Moyenne', compute='_compute_average',
                           store=True, digits=(3, 2))
    decision = fields.Selection([
        ('validated', 'Validé'),
        ('to_improve', 'À améliorer'),
        ('rejected', 'Rejeté'),
    ], string='Décision', compute='_compute_decision', store=True)

    _intensity_range = models.Constraint(
        'CHECK(intensity BETWEEN 1 AND 5)', "L'intensité doit être entre 1 et 5.")
    _longevity_range = models.Constraint(
        'CHECK(longevity BETWEEN 1 AND 5)', "La longévité doit être entre 1 et 5.")
    _balance_range = models.Constraint(
        'CHECK(balance BETWEEN 1 AND 5)', "L'équilibre doit être entre 1 et 5.")

    @api.depends('intensity', 'longevity', 'balance')
    def _compute_average(self):
        for rec in self:
            rec.average = (rec.intensity + rec.longevity + rec.balance) / 3.0

    @api.depends('average')
    def _compute_decision(self):
        for rec in self:
            if rec.average >= 4:
                rec.decision = 'validated'
            elif rec.average >= 3:
                rec.decision = 'to_improve'
            else:
                rec.decision = 'rejected'