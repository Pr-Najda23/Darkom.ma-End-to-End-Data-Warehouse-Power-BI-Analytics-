🏠 Darkom.ma — Data Engineering & BI Pipeline Project
📌 Contexte du projet

Darkom.ma est une plateforme marocaine d’annonces immobilières permettant la publication d’offres de vente et de location de biens immobiliers à travers le Maroc.

Les données générées sont riches mais hétérogènes, nécessitant un pipeline de traitement complet avant toute analyse décisionnelle.

Ce projet vise à concevoir une architecture data moderne et industrielle, allant de la donnée brute jusqu’aux dashboards Power BI.

🔁 Architecture globale

Le pipeline suit une architecture standard de Data Engineering :

CSV (Source)
   ↓
Staging Layer
   ↓
Clean Layer
   ↓
Data Warehouse (BI Schema)
   ↓
Power BI Dashboards


🎯 Objectifs du projet

Construire un pipeline de données complet et industriel
Transformer des données brutes en dataset exploitable
Concevoir un Data Warehouse optimisé pour l’analyse
Développer des dashboards interactifs sous Power BI
Appliquer les bonnes pratiques de Data Engineering

🗂️ Structure du Data Warehouse
staging → données brutes chargées depuis CSV
clean → données nettoyées et standardisées
bi_schema → modèle dimensionnel (Star / Snowflake)
⚙️ Préparation de l’environnement
Installation de PostgreSQL
Création de la base : darkom_dwh
Organisation du projet en couches :
staging
clean
warehouse (bi_schema)
📥 Staging Layer
Source de données :

darkom_annonces.csv

Colonnes principales :
annonce_id
date_publication
titre
ville, quartier
type_bien (Appartement, Villa, Terrain, Bureau)
transaction (Vente, Location)
prix (MAD)
surface (m²)
nb_chambres, nb_salles_bain
etage
annee_construction
Actions :
Import du CSV vers PostgreSQL
Vérification de l’intégrité des données
Mise en place de logs de chargement

👉 Cette couche est temporaire et sert uniquement au stockage initial.

🧹 Clean Layer
Nettoyage des données :
Suppression des doublons
Gestion des valeurs manquantes
Détection des valeurs aberrantes
Standardisation des formats
Données concernées :
date_publication
quartier
nb_chambres / nb_salles_bain
etage
annee_construction
type_bien / transaction
prix / surface
Normalisation :
Uniformisation des villes
Harmonisation des types de biens
Standardisation des transactions
Conversion des types de données

🧠 Feature Engineering

Création de variables analytiques :

💰 Prix par m²

🏠 Âge du bien immobilier

📊 Catégories de prix :

Économique
Moyen
Haut standing
Luxe
📐 Catégories de surface :
Petit (< 80 m²)
Moyen (80–150 m²)
Grand (> 150 m²)


📅 Dimensions temporelles :
Année
Mois
Trimestre


🏗️ Modélisation du Data Warehouse
Modèle utilisé :
Star Schema / Snowflake Schema / Galaxy Schema
Structure :


📊 Table de faits :
prix
surface
métriques principales


📚 Dimensions :
temps
localisation (ville, quartier)
type de bien
transaction
Optimisations :
Indexation des clés
Relations cohérentes entre tables
Contrôle de qualité des données


📤 Chargement dans le BI Schema
Chargement des données propres dans bi_schema
Optimisation des performances
Gestion des relations entre tables
Nettoyage de la staging après validation


🔍 Validation des données
Vérification de la cohérence du Data Warehouse
Contrôle de l’intégrité des relations
Validation de la complétude des données BI


📊 Power BI Integration
Connexion :
PostgreSQL → bi_schema
Power Query :
Nettoyage final
Vérification des types
Filtrage des outliers
Optimisation du modèle

📈 Mesures DAX
Prix moyen des annonces
Nombre total d’annonces
Prix moyen par ville
Prix moyen au m²
Surface moyenne
Croissance des annonces dans le temps
Répartition des types de biens

📊 Dashboards


1️⃣ Vue Globale du Marché
KPIs principaux
Nombre d’annonces
Prix moyen
Répartition par ville
Vente vs Location
Évolution temporelle


2️⃣ Analyse des Prix
Distribution des prix
Prix moyen au m²
Comparaison des segments
Analyse par catégorie de prix


3️⃣ Analyse Géographique
Carte des annonces
Prix par ville / quartier
Top zones les plus chères
Répartition géographique


4️⃣ Analyse des Tendances
Évolution des prix
Volume des annonces
Analyse saisonnière
Comparaison N vs N-1


🎛️ Filtres interactifs
Ville
Type de bien
Transaction
Prix
Surface
Période

👉 Tous les visuels sont dynamiques et interconnectés.

👨‍💻 Technologies utilisées

PostgreSQL (Data Warehouse)
Python (ETL & processing)
Power Query (transformation)
Power BI (visualisation)
DAX (mesures et KPIs)
🚀 Résultat

Un pipeline complet de Data Engineering transformant des données immobilières brutes en un système décisionnel interactif et exploitable via Power BI.
