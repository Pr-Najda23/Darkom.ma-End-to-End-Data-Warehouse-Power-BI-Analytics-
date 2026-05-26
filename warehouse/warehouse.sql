CREATE SCHEMA IF NOT EXISTS bi_schema;

DROP TABLE IF EXISTS bi_schema.fact_annonces;

CREATE TABLE bi_schema.fact_annonces (
    annonce_id VARCHAR(15) PRIMARY KEY,
    date_id INT,
    location_id INT,
    bien_id INT,
    prix_dh NUMERIC(12,2),
    surface_m2 NUMERIC(12,2),
    nb_chambres INT,
    nb_salles_bain INT,
    etage INT,
    annee_construction INT,
    prix_m2 NUMERIC(12,2),
    age_bien INT
);

DROP TABLE IF EXISTS bi_schema.dim_date;

CREATE TABLE bi_schema.dim_date (
    date_id SERIAL PRIMARY KEY,
    date_publication DATE,
    annee INT,
    mois INT,
    trimestre INT
);

DROP TABLE IF EXISTS bi_schema.dim_location;

CREATE TABLE bi_schema.dim_location (
    location_id SERIAL PRIMARY KEY,
    ville VARCHAR(100),
    quartier VARCHAR(150)
);

DROP TABLE IF EXISTS bi_schema.dim_bien;

CREATE TABLE bi_schema.dim_bien (
    bien_id SERIAL PRIMARY KEY,
    type_bien VARCHAR(50),
    transaction VARCHAR(50),
    categorie_prix VARCHAR(50),
    categorie_surface VARCHAR(50)
);

-- Index fact table
CREATE INDEX idx_fact_date ON bi_schema.fact_annonces(date_id);
CREATE INDEX idx_fact_location ON bi_schema.fact_annonces(location_id);
CREATE INDEX idx_fact_bien ON bi_schema.fact_annonces(bien_id);

-- Index dimensions
CREATE INDEX idx_dim_location_ville ON bi_schema.dim_location(ville);
CREATE INDEX idx_dim_date_annee ON bi_schema.dim_date(annee);