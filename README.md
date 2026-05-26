# 🏢 DARKOM.ma — Business Intelligence & Real Estate Data Engineering Pipeline

A complete end-to-end data pipeline and interactive Power BI solution designed to ingest, clean, model, and visualize Moroccan real estate market data (Source: Avito.ma).

---

## 📊 Project Overview

This industrial data project transforms heterogeneous and unstructured property listings into a high-performance dimensional data warehouse. 

**Data Flow Architecture:**
`Source (CSV) ──> Staging Layer ──> Clean Layer ──> Data Warehouse (bi_schema) ──> Power BI`

### 💡 Key Metrics

* **Total Listings:** 1.41K
* **Market Average Price:** 1.70M MAD
* **Average Price per m²:** 9.62K MAD/m²
* **Average Surface:** 177.23 m²

---

## 📁 Data Pipeline Architecture (ETL)

### 1. 🏗️ Infrastructure & Environment Setup
* **Containerization:** PostgreSQL database instance deployed via **Docker** and **Docker Compose**.
* **Database Creation:** Dedicated production database named `darkom_dwh`.
* **Isolation:** Strict separation of schemas (`staging`, `clean`, `bi_schema`) to isolate processing stages.

### 2. 📥 Ingestion & Staging Layer
* **Raw Ingestion:** Bulk loading of the raw `darkom_annonces.csv` dataset into temporary staging tables.
* **Traceability:** Implementation of basic logging mechanisms to trace loaded row counts and check ingestion integrity.
* **Maintenance:** Automated cleaning/resetting of the staging area after successful data moves.

### 3. 🧼 Clean Layer & Standardisation
* **Data Quality:** Deduplication and robust missing value imputation for critical features (dates, locations, property attributes).
* **Outlier Filtering:** Statistical filtering of anomalous entries based on unrealistic `prix` and `surface` thresholds.
* **Standardization:** Orthographic normalization of Moroccan city names, transaction types (*Vente, Location*), and property types (*Appartement, Villa, Terrain, Bureau*).
* **Data Typing:** Strict conversion of string timestamps to native `DATE` types and securing numeric fields for aggregation.

### 4. ⚙️ Feature Engineering
Enrichment of the cleaned dataset with derived business variables:
* **Price per m²:** Calculated as $Prix / Surface$ to enable real unit value comparisons.
* **Estimated Property Age:** Derived dynamically from the property's construction year.
* **Market Segmentation:** * *Price Categories:* Économique, Moyen, Haut standing, Luxe.
  * *Surface Categories:* Petit ($< 80 m²$), Moyen ($80\text{--}150 m²$), Grand ($> 150 m²$).
* **Time Dimensions:** Extraction of Year, Month, and Quarter variables for advanced timeline mapping.

### 5. 🗄️ Dimensional Data Warehousing
Modeling of the clean layer into a dimensional star schema within `bi_schema` for optimized BI analytics:
* **Fact Table:** `Fact_Annonces` storing numeric metrics and foreign keys.
* **Dimension Tables:** `Dim_Bien` (features), `Dim_Location` (cities, neighborhoods), and `Dim_Date` (time hierarchy).
* **Optimization:** Definition of primary/foreign key constraints and indexation to ensure rapid cross-filtering and sub-second query execution in Power BI.

---

## 📋 Power BI Report Structure & DAX Metrics

### 🔬 Data Refinement (Power Query)
* Native connection to the PostgreSQL `bi_schema` warehouse.
* Last-mile data type checks and row-filtering to leverage optimal VertiPaq memory compression.

### 📐 Advanced Measures (DAX)
Implementation of calculated enterprise metrics:
* **Volume:** `Total Annonces = COUNT(Fact_Annonces[annonce_id])`
* **Market Pricing:** `Prix Moyen`, `Prix Moyen m²`, `Surface Moyenne`
* **Time Intelligence:** `Growth Rate` calculation to compare period $N$ vs $N-1$.

---

## 🎨 Dashboard Design & UI/UX Strategy

The visualization layers are built across **4 interactive dashboards** applying a **Modern Dark Theme** (Burgundy background `#4A1525`, rounded visual corners at `12px`, and soft pink/cream **Glow Effects** behind charts for enhanced depth perception and layout clarity):

### 1. 🌍 Vue Globale du Marché
* High-level executive KPIs using card visuals.
* Listing volumes by city (histograms and donut charts) and transaction type splits.

### 2. 💰 Analyse des Prix
* Price distribution metrics and unit price ($MAD/m²$) benchmarking.
* Inventory concentration analysis across price segments (*Luxe vs Économique*).

### 3. 📍 Analyse Géographique
* Dynamic map visualization linking market prices to geographic locations.
* Core neighborhood listing densities identified using a conditional-formatted *Treemap*.

### 4. 📈 Analyse des Tendances
* Combined line/bar charts analyzing real estate seasonal behaviors.
* Historical cross-timeline trend analysis between 2023 and 2024.

---

## 🎛️ Interactive Filters (Slicers)
All report pages are synchronized and fully interactive, allowing slicing by: *City, Property Type, Transaction, Price Range, Surface Range, and Time Period*.

---

## 📂 Project Repository Structure

```text
DARKOM_BI_PROJECT/
│
├── 📁 docker/
│   └── 📄 docker-compose.yml     # PostgreSQL Data Warehouse infrastructure configuration
│
├── 📁 scripts/
│   └── 🐍 etl_pipeline.py        # Python ETL cleaning, standardisation & feature engineering
│
├── 📁 screenshots/               # Power BI final UI/UX dashboard screenshots
│   ├── 🖼️ vue_globale.png
│   ├── 🖼️ analyse_prix.png
│   ├── 🖼️ analyse_geo.png
│   └── 🖼️ analyse_tendances.png
│
├── 📁 power_bi/
│   └── 📊 darkom_dashboard.pbix  # Main Power BI application file (Star Schema & DAX)
│
└── 📄 README.md                  # Project technical documentation
🛠️ Tech Stack
Languages: Python, SQL, DAX

Libraries: Pandas, SQLAlchemy

Infrastructure: PostgreSQL, Docker, Docker Compose

Visualization: Power BI Desktop, Power Query, Bing Maps