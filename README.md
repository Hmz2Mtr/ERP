# TP - Gestion des Tickets

Module Odoo 17.0 pour la gestion des tickets de support.

## 📋 Description

Ce module permet de gérer un système de tickets/issues avec :

- **Catégories** : Bug, Amélioration, Question, Support Technique
- **Priorités** : Basse, Normale, Haute, Urgente
- **Statuts** : Nouveau, En Cours, Résolu, Fermé
- **Suivi** : Date de création, assignation, résolution

## 🚀 Installation

### Prérequis

- Docker Desktop installé et démarré
- Ports 8070 et 5433 disponibles

### Démarrage

1. **Lancer les conteneurs** :
```bash
docker-compose up -d
```

2. **Attendre le démarrage** (30-60 secondes)

3. **Accéder à Odoo** : http://localhost:8070

4. **Créer la base de données** :
   - Nom : `ticket_db`
   - Email : `admin@example.com`
   - Mot de passe : `admin`

5. **Installer le module** :
   - Aller dans Applications
   - Rechercher "TP - Gestion des Tickets"
   - Cliquer sur "Installer"

## 📊 Vues Disponibles

- **Vue Kanban** : Visualisation par colonnes de statut
- **Vue Liste** : Tableau avec couleurs selon priorité
- **Vue Formulaire** : Création/édition détaillée

## 🛠️ Commandes Utiles

```bash
# Démarrer
docker-compose up -d

# Arrêter
docker-compose down

# Voir les logs
docker logs ticket_app

# Redémarrer
docker restart ticket_app
```

## 📁 Structure du Module

```
tp_gestion_tickets/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   └── ticket.py
├── views/
│   └── ticket_views.xml
└── security/
    └── ir.model.access.csv
```

## 🎓 Objectifs Pédagogiques

- Comprendre l'architecture modulaire d'Odoo
- Maîtriser les champs de type Selection
- Créer des vues Kanban, Liste et Formulaire
- Gérer les priorités et statuts
- Utiliser Docker pour le déploiement

## 👤 Auteur

Projet développé dans le cadre d'un TP ERP avec Odoo 17.0

## 📄 Licence

Ce projet est destiné à des fins éducatives.
