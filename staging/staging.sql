create schema if not exists staging;
create table if not exists staging.staging_darkom(
    annonce_id varchar(15),
    date_publication date,
    titre varchar(100),
    ville varchar(100),
    quartier varchar(40),
    type_bien varchar(40),
    transaction varchar(40),
    prix numeric(12,2),
    surface numeric(12,2),
    nb_chambres int,
    nb_salles_bain int,
    etage int,
    annee_construction int
);