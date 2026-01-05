from odoo import models, fields, api # type: ignore

class Reclamation(models.Model):
    _name = 'gestion.reclamation'
    _description = 'Réclamation Interne'
    _order = 'date_creation desc'

    name = fields.Char(string='Numéro', required=True, copy=False)
    titre = fields.Char(string='Titre', required=True)
    description = fields.Text(string='Description', required=True)
    employe_id = fields.Many2one('hr.employee', string='Employé', 
                                  required=True)
    departement_id = fields.Many2one('hr.department', string='Département')
    date_creation = fields.Date(string='Date de création', 
                                 default=fields.Date.today, readonly=True)
    date_resolution = fields.Date(string='Date de résolution')
    priorite = fields.Selection([
        ('faible', 'Faible'),
        ('moyenne', 'Moyenne'),
        ('haute', 'Haute')
    ], string='Priorité', default='moyenne', required=True)
    
    statut = fields.Selection([
        ('nouveau', 'Nouveau'),
        ('en_cours', 'En cours'),
        ('resolu', 'Résolu'),
        ('ferme', 'Fermé')
    ], string='Statut', default='nouveau', required=True)
    
    commentaire = fields.Text(string='Commentaire/Solution')
    
    def action_set_en_cours(self):
        self.statut = 'en_cours'
    
    def action_set_resolu(self):
        self.statut = 'resolu'
        self.date_resolution = fields.Date.today()
    
    def action_set_ferme(self):
        self.statut = 'ferme'