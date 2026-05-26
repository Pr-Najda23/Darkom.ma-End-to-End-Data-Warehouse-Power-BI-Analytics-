CREATE TABLE clean.cls_annonces (
    annonce_id INT PRIMARY KEY,
    date_publication DATE,
    titre VARCHAR(255),
    ville VARCHAR(100),
    quartier VARCHAR(150),
    type_bien VARCHAR(50),
    transaction VARCHAR(50), 
    prix_dh NUMERIC(12, 2),        
    surface_m2 INT,              
    nb_chambres INT,
    nb_salles_bain INT,
    etage INT,                    
    annee_construction INT,
    date_nettoyage TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);