import pandas as pd
import matplotlib.pyplot as plt


df = dataset.copy()

# Regroupement des données par mois et année

df = df.groupby('mois_annee', as_index=False).agg({
    'Commandes Livrées': 'sum',
    'Commandes Non Livrées': 'sum',
    'Taux Commandes Livrées (%)': 'mean'
})

# Création du graphique en courbe du taux de livraison par mois
plt.plot(df['mois_annee'], df['Taux Commandes Livrées (%)'])

# Titre du graphique
plt.title("Taux de livraison par mois")

# Libellé de l'axe des abscisses
plt.xlabel("Mois")

# Libellé de l'axe des ordonnées
plt.ylabel("Taux de livraison (%)")

# Rotation des labels de l'axe X 
plt.xticks(rotation=45)


plt.tight_layout()

# Affichage du graphique
plt.show()
