# README – Projet Power BI  
## Construction d’un Entrepôt Décisionnel et Tableau de Bord 


## 1. Contexte et Objectif du Projet

Ce projet a été réalisé dans le cadre du module TBI-SIG – Master 2 Big Data Analytics.  
Il vise à démontrer la capacité de Power BI à prendre en charge **l’ensemble du cycle décisionnel**.

 **Toutes les étapes d’ETL ont été réalisées exclusivement avec Power BI**, en utilisant :
- Power Query (Extract – Transform – Load)
- Modélisation en étoile
- Mesures DAX
- Visualisations interactives
- Scripts Python intégrés

### Objectifs principaux :
- Intégrer des données hétérogènes (SQL Server + Excel)
- Nettoyer et transformer les données dans Power BI
- Construire un modèle décisionnel en étoile
- Créer des indicateurs de performance (KPI)
- Concevoir un tableau de bord décisionnel professionnel

## 2. Périmètre Technique du Projet

### Outil principal utilisé
- **Power BI Desktop** (outil central du projet)

### Outils complémentaires
- **SQL Server** : base de données source (Northwind)
- **Microsoft Excel** : sources externes
- **Python** : visualisations avancées intégrées dans Power BI


## 3. Sources de Données

### 3.1 Source SQL Server – Northwind

Base transactionnelle utilisée :
- Customers
- Orders
- Employees
- Employees Territories
- Territories
- Region

Ces tables représentent des données opérationnelles normalisées.

### 3.2 Sources Excel

Fichiers utilisés :
- customers.xlsx
- employees.xlsx
- orders.xlsx

Objectif :
- Simuler des sources hétérogènes
- Tester la capacité de Power BI à fusionner plusieurs systèmes


## 4. Architecture Décisionnelle Mise en Place

### 4.1 Architecture Générale


SQL Server + Excel
        ↓
Power BI – Power Query (ETL)
        ↓
Modèle Décisionnel en Étoile
        ↓
Mesures DAX
        ↓
Tableau de Bord Power BI

### 4.2 Choix du Modèle en Étoile

Le modèle en étoile a été retenu car :
- Il simplifie l’analyse métier
- Il améliore les performances
- Il est parfaitement adapté au langage DAX
- Il est le standard des systèmes décisionnels


## 5. ETL Réalisé avec Power Query (Power BI)

Power Query a été utilisé comme **outil ETL principal**.

### 5.1 Extraction (Extract)

Importation des données via :
- Get Data → SQL Server
- Get Data → Excel

Les données SQL et Excel sont chargées séparément avant transformation.


### 5.2 Transformation (Transform)

Les transformations suivantes ont été appliquées :

#### Nettoyage des données
- Suppression des colonnes inutiles
- Harmonisation des noms de colonnes
- Correction des types (Date, Numérique, Texte)

#### Fusion des sources (Merge)
- Customers (SQL) + customers.xlsx
- Employees (SQL) + employees.xlsx
- Orders (SQL) + orders.xlsx

#### Création des clés techniques
- Ajout de colonnes **Index**
- Renommage en :
  - id_seqClient
  - id_seqEmployee
  - id_seqTemps

Ces clés sont :
- Séquentielles
- Uniques
- Indépendantes des systèmes sources

### 5.3 Chargement (Load)

Les tables transformées sont chargées dans le modèle Power BI :
- Dimensions
- Table de faits

Power BI agit ici comme un **mini-entrepôt de données**.



## 6. Construction des Dimensions

### 6.1 Dimension Temps (Dim_Temps)

Créée à partir des dates de commandes.

Attributs générés :
- Année
- Mois_Année

Objectif :
- Analyse temporelle
- Tendances et saisonnalité


### 6.2 Dimension Client (Dim_Client)

Attributs principaux :
- Nom du client
- Pays
- Ville

Objectif :
- Analyse des commandes par client et par pays


### 6.3 Dimension Employé (Dim_Employee)

Attributs :
- Nom
- Prénom
- Territoire
- Région

Objectif :
- Analyse de la performance individuelle
- Comparaison des employés

---

## 7. Construction de la Table de Faits

La table de faits centralise les mesures.

Contenu :
- OrderID
- Clés étrangères vers les dimensions
- Dates de commande et de livraison
- Mesures calculées

Jointures réalisées :
- Fact ↔ Dim_Client
- Fact ↔ Dim_Employee
- Fact ↔ Dim_Temps


## 8. Modélisation dans Power BI

Relations créées :
- One-to-Many
- Filtrage à sens unique

Avantages :
- Calculs DAX fiables
- Bonnes performances
- Modèle clair et maintenable



## 9. Mesures DAX Créées

Exemples de KPI :

- Total Commandes
- Commandes Livrées
- Commandes Non Livrées
- Taux de Livraison (%)
- Taux de Non Livraison (%)
- Délai Moyen de Livraison

Ces mesures sont dynamiques et filtrables par :
- Temps
- Client
- Employé
- Pays


## 10. Visualisations et Tableau de Bord

### Visualisations principales :
- Cartes KPI
- Graphiques temporels (mois / année)
- Répartition géographique des commandes
- Performance des employés
- Analyse des retards de livraison

### Visualisations Python :
- Distribution des délais de livraison
- Évolution du taux de livraison par mois

### Bibliothèques Python et justification
Les scripts Python sont exécutés dans Power BI via le visuel Python. Les bibliothèques utilisées sont
standards et adaptées à l’analyse décisionnelle.
- pandas : manipulation et nettoyage des données
- matplotlib : visualisations personnalisées
- seaborn : graphiques statistiques avancé


## 11. Justification des Choix Techniques

### Power BI comme outil unique
- Centralisation de l’ETL, du modèle et de la visualisation
- Réduction de la complexité technique
- Facilité de maintenance

### Power Query
- ETL visuel et reproductible
- Gestion native des sources multiples

### DAX
- Calculs décisionnels avancés
- Indicateurs dynamiques

### Python
- Analyses statistiques approfondies
- Complément aux visuels standards



## 12. Reproductibilité des Résultats

Pour reproduire les résultats :
1. Installer Power BI Desktop
2. Connecter les mêmes sources SQL et Excel
3. Rafraîchir les données
4. Vérifier le modèle relationnel
5. Ouvrir le tableau de bord


## 13. Conclusion

Ce projet démontre que **Power BI peut assurer à lui seul** :
- L’intégration des données
- Les transformations ETL
- La modélisation décisionnelle
- L’analyse avancée
- La visualisation professionnelle
