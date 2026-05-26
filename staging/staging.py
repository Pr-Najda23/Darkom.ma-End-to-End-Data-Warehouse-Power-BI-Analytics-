import pandas as pd
import psycopg2
import logging
import os
from sqlalchemy import create_engine

# LOGGING SAFE
os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    filename="logs/staging.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ENV VARIABLES
DB_HOST = os.getenv("DB_HOST","localhost")
DB_NAME = os.getenv("POSTGRES_DB","darkom_dwh")
DB_USER = os.getenv("POSTGRES_USER","postgres")
DB_PASS = os.getenv("POSTGRES_PASSWORD","Najda23")
DB_PORT = os.getenv("DB_PORT","5432")
engine = create_engine(
        f"postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}")

with engine.begin() as conn:
    with open("staging/staging.sql", "r") as f:
        conn.exec_driver_sql(f.read())

logging.info("tables enregistres")

# LOAD DATA
df = pd.read_csv("data/darkom-annonces.csv")

df.to_sql("staging_darkom",engine,if_exists="append",schema='staging',index=False)

logging.info("les donnees executent ")