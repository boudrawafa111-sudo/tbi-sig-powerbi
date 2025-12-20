CREATE TABLE Dim_Temps (
    id_temps INT IDENTITY(1,1) PRIMARY KEY,
    annee INT NOT NULL,
    mois_annee VARCHAR(7) NOT NULL
);
