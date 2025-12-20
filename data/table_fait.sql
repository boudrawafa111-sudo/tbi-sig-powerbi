IF OBJECT_ID('Fact_Commandes', 'U') IS NOT NULL
    DROP TABLE Fact_Commandes;
GO

CREATE TABLE Fact_Commandes (
    id_fact INT IDENTITY(1,1) PRIMARY KEY,
    id_seqClient INT NOT NULL,
    id_seqEmployee INT NOT NULL,
    id_temps INT NOT NULL,
    CustomerID INT,
    EmployeeID INT,
    OrderID INT,
    OrderDate DATE,
    ShippedDate DATE,
    mois_annee VARCHAR(20),
    source_prod VARCHAR(50),
    Total_Commandes INT,
    Commandes_Livrees INT,
    Commandes_Non_Livrees INT,
    Delivery_Delay INT,
    Taux_Commandes_Livrees DECIMAL(5,2),
    Taux_Commandes_Non_Livrees DECIMAL(5,2)
);
GO

ALTER TABLE Fact_Commandes
ADD CONSTRAINT FK_Fact_Commandes_Client
FOREIGN KEY (id_seqClient)
REFERENCES Dim_Client(id_seqClient);
GO

ALTER TABLE Fact_Commandes
ADD CONSTRAINT FK_Fact_Commandes_Employee
FOREIGN KEY (id_seqEmployee)
REFERENCES Dim_Employee(id_seqEmployee);
GO

ALTER TABLE Fact_Commandes
ADD CONSTRAINT FK_Fact_Commandes_Temps
FOREIGN KEY (id_temps)
REFERENCES Dim_Temps(id_temps);
GO
