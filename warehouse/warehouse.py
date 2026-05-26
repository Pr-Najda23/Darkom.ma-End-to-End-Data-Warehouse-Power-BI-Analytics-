import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os
import logging

# ======================================================
# LOGGING
# ======================================================

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/warehouse.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Début pipeline GOLD.")

# ======================================================
# LOAD ENV (FIXED)
# ======================================================

load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")   # FIXED
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASSWORD")
DB_PORT = os.getenv("DB_PORT")

try:

    # ==================================================
    # CONNECTION
    # ==================================================

    engine = create_engine(
        f"postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )

    logging.info("Connexion OK")

    # ==================================================
    # RESET SCHEMA
    # ==================================================

    with engine.begin() as conn:
        conn.execute(text("DROP SCHEMA IF EXISTS gold CASCADE;"))
        conn.execute(text("CREATE SCHEMA gold;"))

    # ==================================================
    # LOAD DATA (FIXED TABLE)
    # ==================================================

    df = pd.read_sql("SELECT * FROM clean.cls_annonces;", engine)

    logging.info(f"Data loaded: {df.shape}")

    # ==================================================
    # DIM VILLE
    # ==================================================

    dim_ville = df[['ville']].drop_duplicates().reset_index(drop=True)
    dim_ville['ville_id'] = "VILLE" + (dim_ville.index + 1).astype(str)

    dim_ville.to_sql("dim_ville", engine, schema="gold", if_exists="replace", index=False)

    # ==================================================
    # DIM TYPE BIEN
    # ==================================================

    dim_type_bien = df[['type_bien', 'categorie_surface']].drop_duplicates().reset_index(drop=True)
    dim_type_bien['type_bien_id'] = "TB" + (dim_type_bien.index + 1).astype(str)

    dim_type_bien.to_sql("dim_type_bien", engine, schema="gold", if_exists="replace", index=False)

    # ==================================================
    # DIM TRANSACTION
    # ==================================================

    dim_transaction = df[['transaction']].drop_duplicates().reset_index(drop=True)
    dim_transaction['transaction_id'] = "TR" + (dim_transaction.index + 1).astype(str)

    dim_transaction.to_sql("dim_transaction", engine, schema="gold", if_exists="replace", index=False)

    # ==================================================
    # DIM CATEGORIE PRIX
    # ==================================================

    dim_categorie_prix = df[['categorie_prix']].drop_duplicates().reset_index(drop=True)
    dim_categorie_prix['categorie_prix_id'] = "CP" + (dim_categorie_prix.index + 1).astype(str)

    dim_categorie_prix.to_sql("dim_categorie_prix", engine, schema="gold", if_exists="replace", index=False)

    # ==================================================
    # FACT TABLE (SAFE VERSION)
    # ==================================================

    fact = df.merge(dim_ville, on="ville", how="left")
    fact = fact.merge(dim_type_bien, on=["type_bien", "categorie_surface"], how="left")
    fact = fact.merge(dim_transaction, on="transaction", how="left")
    fact = fact.merge(dim_categorie_prix, on="categorie_prix", how="left")

    fact_final = fact[[
        "annonce_id",
        "ville_id",
        "type_bien_id",
        "transaction_id",
        "categorie_prix_id",
        "prix_dh",
        "surface_m2",
        "nb_chambres",
        "nb_salles_bain",
        "etage",
        "prix_m2"
    ]]

    fact_final.to_sql("fact_annonces", engine, schema="gold", if_exists="replace", index=False)

    print("✅ GOLD OK")

except Exception as e:
    logging.exception(e)
    print("❌ ERROR:", e)