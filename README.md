# TP - Gestion des Projets

Module Odoo 17.0 pour la gestion des projets étudiants.

## 📋 Description

Ce module permet de gérer un système de projets étudiants avec :

- **Catégories** : Mini-Projet, PFE (Projet de Fin d'Études), Stage, Projet de Recherche
- **Priorités** : Faible, Moyenne, Élevée, Critique
- **Statuts** : Proposé, En Développement, En Test, Terminé, Soutenu
- **Suivi** : Date de début, assignation d'équipe, date de fin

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
   - Nom : `projet_db`
   - Email : `admin@example.com`
   - Mot de passe : `admin`

5. **Installer le module** :
   - Aller dans Applications
   - Rechercher "TP - Gestion des Projets"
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
docker logs projet_app

# Redémarrer
docker restart projet_app
```

## 📁 Structure du Module

```
tp_gestion_projets/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   └── projet.py
├── views/
│   └── projet_views.xml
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
