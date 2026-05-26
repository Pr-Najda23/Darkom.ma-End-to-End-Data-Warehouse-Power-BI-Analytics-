import os
import pandas as pd
import logging
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

# شحن متغيرات البيئة من ملف .env
load_dotenv()

# إنشاء مجلد السجلات إذا لم يكن موجوداً
os.makedirs("logs", exist_ok=True)

# إعدادات الـ Logging لتتبع الأخطاء والعمليات
logging.basicConfig(
    filename="logs/bi_load.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# إنشاء اتصال بقاعدة البيانات
engine = create_engine(
    f"postgresql+psycopg2://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
)

def load_bi():
    try:
        logging.info("START BI LOAD")

        # 1. قراءة البيانات النظيفة من جدول المرحلة (Staging)
        df = pd.read_sql("SELECT * FROM clean.cls_annonces", engine)

        # تحويل التاريخ للتأكد من عدم حدوث الخطأ القديم f405
        if "date_publication" in df.columns:
            df["date_publication"] = pd.to_datetime(df["date_publication"]).dt.date

        with engine.begin() as conn:

            # =========================================
            # بُعد التاريخ: DIM DATE
            # =========================================
            dim_date = df[[
                "date_publication",
                "annee_publication",
                "mois_publication",
                "trimestre_publication"
            ]].drop_duplicates().dropna().reset_index(drop=True)

            # تغيير أسماء الأعمدة لتطابق الهيكل الجديد في قاعدة البيانات
            dim_date = dim_date.rename(columns={
                "annee_publication": "annee",
                "mois_publication": "mois",
                "trimestre_publication": "trimestre"
            })

            existing_dates = pd.read_sql(
                "SELECT date_publication FROM bi_schema.dim_date", conn
            )
            if not existing_dates.empty:
                existing_dates["date_publication"] = pd.to_datetime(existing_dates["date_publication"]).dt.date
            
            # تصفية التواريخ لإدخال البيانات الجديدة فقط وتجنب التكرار
            dim_date = dim_date[~dim_date["date_publication"].isin(existing_dates["date_publication"])]

            if not dim_date.empty:
                dim_date.to_sql("dim_date", conn, schema="bi_schema", if_exists="append", index=False)
                logging.info(f"dim_date: {len(dim_date)} rows inserted")

            # =========================================
            # بُعد الموقع: DIM LOCATION
            # =========================================
            dim_location = df[["ville", "quartier"]].drop_duplicates().dropna().reset_index(drop=True)

            existing_loc = pd.read_sql("SELECT ville, quartier FROM bi_schema.dim_location", conn)
            dim_location = dim_location.merge(
                existing_loc, on=["ville", "quartier"], how="left", indicator=True
            ).query('_merge == "left_only"').drop(columns=["_merge"])

            if not dim_location.empty:
                dim_location.to_sql("dim_location", conn, schema="bi_schema", if_exists="append", index=False)
                logging.info(f"dim_location: {len(dim_location)} rows inserted")

            # =========================================
            # بُعد العقار: DIM BIEN
            # =========================================
            dim_bien = df[[
                "type_bien",
                "transaction",
                "categorie_prix",
                "categorie_surface"
            ]].drop_duplicates().dropna().reset_index(drop=True)

            existing_bien = pd.read_sql("SELECT type_bien, transaction FROM bi_schema.dim_bien", conn)
            dim_bien = dim_bien.merge(
                existing_bien, on=["type_bien", "transaction"], how="left", indicator=True
            ).query('_merge == "left_only"').drop(columns=["_merge"])

            if not dim_bien.empty:
                dim_bien.to_sql("dim_bien", conn, schema="bi_schema", if_exists="append", index=False)
                logging.info(f"dim_bien: {len(dim_bien)} rows inserted")

            logging.info("✅ DIMENSIONS LOADED SUCCESSFULLY")

            # =========================================
            # جدول الحقائق: FACT TABLE MAPPING
            # =========================================
            # جلب المعرفات (IDs) من الجداول السليمة مع إزالة أي تكرار محتمل قبل الدمج
            date_ids = pd.read_sql("SELECT date_id, date_publication FROM bi_schema.dim_date", conn).drop_duplicates(subset=["date_publication"])
            if not date_ids.empty:
                date_ids["date_publication"] = pd.to_datetime(date_ids["date_publication"]).dt.date

            location_ids = pd.read_sql("SELECT location_id, ville, quartier FROM bi_schema.dim_location", conn).drop_duplicates(subset=["ville", "quartier"])
            bien_ids = pd.read_sql("SELECT bien_id, type_bien, transaction FROM bi_schema.dim_bien", conn).drop_duplicates(subset=["type_bien", "transaction"])

            fact = df.copy()

            # ربط الأعمدة للحصول على المفاتيح البديلة (Surrogate Keys)
            fact = fact.merge(date_ids, on="date_publication", how="left")
            fact = fact.merge(location_ids, on=["ville", "quartier"], how="left")
            fact = fact.merge(bien_ids, on=["type_bien", "transaction"], how="left")

            # تعويض أي قيم فارغة في المعرفات بـ -1 لتفادي مشاكل النوع في قاعدة البيانات
            for col in ["date_id", "location_id", "bien_id"]:
                fact[col] = fact[col].fillna(-1).astype(int)

            # تحديد الأعمدة النهائية المطابقة تماماً لهيكل جدول SQL الخاص بك
            target_cols = [
                "annonce_id", "date_id", "location_id", "bien_id",
                "prix_dh", "surface_m2", "nb_chambres", "nb_salles_bain",
                "etage", "annee_construction", "prix_m2", "age_bien"
            ]
            
            available_cols = [c for c in target_cols if c in fact.columns]
            fact_final = fact[available_cols].copy()
            
            # 🔥 الحل الحاسم: حذف القيم الفارغة والتكرار من المفتاح الأساسي (annonce_id) لضمان نجاح الإدخال
            fact_final = fact_final.dropna(subset=["annonce_id"])
            fact_final = fact_final.drop_duplicates(subset=["annonce_id"])

            # تفريغ جدول الحقائق القديم قبل شحن البيانات الجديدة
            conn.execute(text("TRUNCATE TABLE bi_schema.fact_annonces CASCADE;"))

            # إدخال البيانات النهائية إلى قاعدة البيانات
            fact_final.to_sql(
                "fact_annonces", conn,
                schema="bi_schema",
                if_exists="append",
                index=False
            )
            logging.info(f"✅ FACT LOADED: {len(fact_final)} unique rows inserted")
            print("✅ BI LOAD DONE PERFECTLY")

    except Exception as e:
        print(f"❌ ERROR DETECTED: {e}")
        logging.error(f"❌ BI LOAD ERROR: {e}", exc_info=True)
        raise

if __name__ == "__main__":
    load_bi()