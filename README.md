🏠 DARKOM.ma — End-to-End Data Warehouse & Power BI Analytics

Pipeline de données industriel complet pour l'analyse du marché immobilier marocain (Source : Avito.ma)


📌 Project Overview
DARKOM.ma transforme des annonces immobilières brutes en un Data Warehouse dimensionnel optimisé, connecté à des dashboards Power BI interactifs.
Source (CSV) ──► Staging Layer ──► Clean Layer ──► Data Warehouse (bi_schema) ──► Power BI

📁 Project Structure
darkom_bi/
│
├── data/
│   └── darkom-annonces.csv          # Raw data source
│
├── staging/
│   ├── staging.py                   # Load CSV → PostgreSQL staging table
│   └── staging.sql                  # Staging table schema
│
├── clean/
│   ├── clean.py                     # Data cleaning & feature engineering
│   └── clean.sql                    # Clean layer schema
│
├── warehouse/
│   ├── warehouse.py                 # Load clean data → bi_schema
│   └── warehouse.sql                # Dimensional model (Star Schema)
│
├── Power bi/
│   └── darkom_final.pbix            # Power BI dashboard file
│
├── logs/
│   ├── staging.log
│   ├── clean.log
│   ├── bi_load.log
│   └── warehouse.log
│
├── Dashboard screenshoots/          # Dashboard previews
├── .env                             # DB credentials (not committed)
├── requirements.txt
└── README.md

⚙️ Tech Stack
ToolUsagePythonPipeline orchestrationPostgreSQLStaging, Clean & Warehouse layersPower BIDashboards & DAX measuresPower QueryFinal data prep in Power BISQLData modeling & transformations

🔄 Pipeline Steps
1️⃣ Staging Layer

Import darkom-annonces.csv into PostgreSQL
Integrity check & logging

2️⃣ Clean Layer

Remove duplicates
Handle missing values & outliers
Standardize cities, property types & transactions
Fix data types

3️⃣ Feature Engineering

prix_m2 — Prix par m²
age_bien — Âge estimé du bien
categorie_prix — Économique / Moyen / Haut standing / Luxe
categorie_surface — Petit / Moyen / Grand
Dimensions temporelles : Année, Mois, Trimestre

4️⃣ Data Warehouse (bi_schema)

Modèle en étoile (Star Schema)
Tables de faits + dimensions (localisation, temps, bien)
Indexation & optimisation des relations

5️⃣ Power BI

Connexion directe à PostgreSQL (bi_schema)
4 dashboards interactifs avec filtres dynamiques


📊 Dashboards
DashboardDescriptionVue GlobaleKPIs, répartition par ville & type de bienAnalyse des PrixDistribution, prix/m², segments immobiliersAnalyse GéographiqueTop villes, quartiers, cartes de chaleurAnalyse des TendancesÉvolution temporelle, saisonnalité, N vs N-1


🔑 Key Metrics

📦 Total Listings: ~1.41K annonces
📈 Growth Rate: 4.20%
💰 Avg Price: 1,704,577 MAD
🏙️ Cities covered: Casablanca, Agadir, Rabat & more


