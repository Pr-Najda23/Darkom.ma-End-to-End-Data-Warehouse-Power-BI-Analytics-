import os
import pandas as pd
import logging

from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from dotenv import load_dotenv

# ======================================================
# LOAD ENV
# ======================================================

load_dotenv()

# ======================================================
# LOGGING
# ======================================================

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/clean.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ======================================================
# DB CONNECTION
# ======================================================

url = URL.create(
    "postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(url)

# ======================================================
# CLEAN FUNCTION
# ======================================================

def clean_data():

    logging.info("===== START CLEAN LAYER =====")

    try:

        # ==================================================
        # CREATE CLEAN TABLE
        # ==================================================

        create_table_sql = """
        CREATE SCHEMA IF NOT EXISTS clean;

        DROP TABLE IF EXISTS clean.cls_annonces;

        CREATE TABLE clean.cls_annonces (
            annonce_id VARCHAR(15) PRIMARY KEY,
            date_publication DATE,
            titre VARCHAR(255),
            ville VARCHAR(100),
            quartier VARCHAR(150),
            type_bien VARCHAR(50),
            transaction VARCHAR(50),
            prix_dh NUMERIC(12,2),
            surface_m2 NUMERIC(12,2),
            nb_chambres INT,
            nb_salles_bain INT,
            etage INT,
            annee_construction INT,
            prix_m2 NUMERIC(12,2),
            age_bien INT,
            categorie_prix VARCHAR(50),
            categorie_surface VARCHAR(50),
            annee_publication INT,
            mois_publication INT,
            trimestre_publication INT,
            date_nettoyage TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """

        with engine.begin() as conn:
            conn.execute(text(create_table_sql))

        logging.info("Clean table created")

        # ==================================================
        # LOAD STAGING DATA
        # ==================================================

        query = "SELECT * FROM staging.staging_darkom"
        df = pd.read_sql(query, engine)

        logging.info(f"{len(df)} lignes chargées")

        # ==================================================
        # REMOVE DUPLICATES
        # ==================================================

        df.drop_duplicates(inplace=True)

        # ==================================================
        # MISSING VALUES
        # ==================================================

        df["quartier"] = df["quartier"].fillna("Inconnu")
        df["nb_chambres"] = df["nb_chambres"].fillna(0)
        df["nb_salles_bain"] = df["nb_salles_bain"].fillna(0)
        df["etage"] = df["etage"].fillna(0)
        df["annee_construction"] = df["annee_construction"].fillna(0)
        df["type_bien"] = df["type_bien"].fillna("Inconnu")
        df["transaction"] = df["transaction"].fillna("Inconnu")

        # ==================================================
        # STANDARDIZE DATA
        # ==================================================

        df["ville"] = df["ville"].astype(str).str.strip().str.lower()

        df["type_bien"] = df["type_bien"].astype(str).str.strip().str.lower()

        df["transaction"] = df["transaction"].astype(str).str.strip().str.lower()

        # ==================================================
        # DATE CLEANING
        # ==================================================

        df["date_publication"] = pd.to_datetime(df["date_publication"], errors="coerce")
        df.dropna(subset=["date_publication"], inplace=True)

        # ==================================================
        # NUMERIC CONVERSION
        # ==================================================

        numeric_cols = [
            "prix",
            "surface",
            "nb_chambres",
            "nb_salles_bain",
            "etage",
            "annee_construction"
        ]

        for col in numeric_cols:
            df[col] = (
                df[col]
                .astype(str)
                .str.replace(r"[^\d.]", "", regex=True)
            )
            df[col] = pd.to_numeric(df[col], errors="coerce")

        # ==================================================
        # OUTLIERS
        # ==================================================

        df = df[df["prix"] < 100000000]
        df = df[df["surface"] < 10000]
        df = df[df["nb_chambres"] < 20]

        # ==================================================
        # REMOVE IMPORTANT NULLS
        # ==================================================

        df.dropna(subset=["prix", "surface"], inplace=True)

        # ==================================================
        # FEATURE ENGINEERING
        # ==================================================

        # Prix par m²
        df["prix_m2"] = df["prix"] / df["surface"]

        # Âge du bien
        current_year = pd.Timestamp.now().year
        df["age_bien"] = current_year - df["annee_construction"]
        df["age_bien"] = df["age_bien"].apply(lambda x: x if x >= 0 else None)

        # Catégorie prix
        def prix_category(x):
            if x < 500000:
                return "Économique"
            elif x < 1500000:
                return "Moyen"
            elif x < 3000000:
                return "Haut standing"
            else:
                return "Luxe"

        df["categorie_prix"] = df["prix"].apply(prix_category)

        # Catégorie surface
        def surface_category(x):
            if x < 80:
                return "Petit"
            elif x <= 150:
                return "Moyen"
            else:
                return "Grand"

        df["categorie_surface"] = df["surface"].apply(surface_category)

        # Time features
        df["annee_publication"] = df["date_publication"].dt.year
        df["mois_publication"] = df["date_publication"].dt.month
        df["trimestre_publication"] = df["date_publication"].dt.quarter

        # ==================================================
        # RENAME FINAL COLUMNS
        # ==================================================

        df.rename(columns={
            "prix": "prix_dh",
            "surface": "surface_m2"
        }, inplace=True)

        # ==================================================
        # LOAD TO CLEAN TABLE
        # ==================================================

        df.to_sql(
            "cls_annonces",
            schema="clean",
            con=engine,
            if_exists="append",
            index=False
        )

        logging.info(f"{len(df)} lignes insérées en clean")
        print("✅ CLEAN LAYER SUCCESS")

    except Exception as e:
        logging.error(f"Clean Layer Error: {e}")
        print(f"❌ ERROR: {e}")


# ======================================================
# MAIN
# ======================================================

if __name__ == "__main__":
    clean_data()