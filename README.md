:

🏠 Darkom.ma — BI & Data Pipeline Project
📌 Contexte

Darkom.ma est une plateforme d’annonces immobilières au Maroc.
Ce projet consiste à construire un pipeline de données complet pour transformer des données brutes en analyses décisionnelles via Power BI.

🔁 Architecture

CSV → Staging → Clean → Data Warehouse (bi_schema) → Power BI

🎯 Objectif
Transformer les données immobilières brutes en dataset propre
Construire un Data Warehouse (modèle dimensionnel)
Créer des dashboards interactifs sous Power BI
🗂️ Data Warehouse
staging : données brutes
clean : données nettoyées
bi_schema : modèle final pour analyse
🧹 Traitement des données
Suppression des doublons
Gestion des valeurs manquantes
Standardisation des villes et types de biens
Traitement des outliers (prix, surface)
Feature engineering :
prix/m²
âge du bien
catégories de prix et surface
dimensions temporelles
🏗️ Modèle BI
Table de faits : annonces immobilières
Dimensions :
temps
localisation (ville, quartier)
type de bien
transaction
📊 Power BI
Dashboards :
📌 Vue globale du marché
💰 Analyse des prix
🌍 Analyse géographique
📈 Analyse des tendances
KPI :
Nombre d’annonces
Prix moyen
Prix/m²
Surface moyenne
🎛️ Filtres
Ville
Type de bien
Transaction
Prix
Surface
Date
🛠️ Stack

PostgreSQL • Python • Power BI • DAX • Power Query
