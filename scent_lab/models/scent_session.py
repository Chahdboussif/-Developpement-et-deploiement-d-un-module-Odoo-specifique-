from odoo import _, fields, models
from odoo.exceptions import UserError


class ScentSession(models.Model):
    _name = 'scent.session'
    _description = 'Séance de test olfactif'
    _order = 'date desc, id desc'

    name = fields.Char(string='Nom de la séance', required=True)
    perfume_id = fields.Many2one('scent.perfume', string='Parfum',
                                 required=True, ondelete='restrict', index=True)
    date = fields.Date(string='Date de la séance', required=True,
                       default=fields.Date.context_today)
    responsible_id = fields.Many2one('res.users', string='Responsable',
                                     default=lambda self: self.env.user,
                                     required=True)
    state = fields.Selection([
        ('draft', 'Brouillon'),
        ('in_progress', 'En cours'),
        ('done', 'Terminé'),
    ], string='État', default='draft', required=True, copy=False)

    def action_start(self):
        if any(session.state != 'draft' for session in self):
            raise UserError(_("Seule une séance en brouillon peut être démarrée."))
        self.write({'state': 'in_progress'})

    def action_done(self):
        if any(session.state != 'in_progress' for session in self):
            raise UserError(_("Seule une séance en cours peut être terminée."))
        self.write({'state': 'done'})

    def action_reset_draft(self):
        self.write({'state': 'draft'})
