CREATE TABLE Dim_Employee (
    id_seqEmployee INT IDENTITY(1,1) PRIMARY KEY,
    id_employee_prod INT NOT NULL,
    source_prod VARCHAR(50) NOT NULL,
    Nom NVARCHAR(100),
    Prenom NVARCHAR(100),
    Territory NVARCHAR(100),
    TerritoryDesc NVARCHAR(255),
    Region NVARCHAR(100)
);
