# -*- coding: utf-8 -*-
from odoo import models, fields

class TpProjetEtudiant(models.Model):
    _name = "tp.projet.etudiant"
    _description = "Projet Étudiant"
    
    name = fields.Char(string="Titre du Projet", required=True)
    description = fields.Text(string="Description du Projet")

    priorite = fields.Selection([
        ("basse", "Faible"),
        ("normale", "Moyenne"),
        ("haute", "Élevée"),
        ("urgente", "Critique"),
    ], string="Urgence", default="normale")

    categorie = fields.Selection([
        ("mini_projet", "Mini-Projet"),
        ("pfe", "PFE (Projet de Fin d'Études)"),
        ("stage", "Stage"),
        ("recherche", "Projet de Recherche"),
    ], string="Type de Projet", default="mini_projet")

    assigne_a = fields.Char(string="Étudiant(s) / Équipe")

    statut = fields.Selection([
        ("propose", "Proposé"),
        ("en_dev", "En Développement"),
        ("en_test", "En Test"),
        ("termine", "Terminé"),
        ("soutenu", "Soutenu"),
    ], string="Statut", default="propose")

    date_creation = fields.Datetime(string="Date de Début", default=fields.Datetime.now)
    date_resolution = fields.Datetime(string="Date de Fin")