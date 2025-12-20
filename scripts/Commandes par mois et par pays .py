import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Filtrer les 10 premiers pays selon le total des commandes
top_countries = dataset.groupby('Country')['Total Commandes'].sum().nlargest(10).index
dataset_top = dataset[dataset['Country'].isin(top_countries)]

# Filtrer les 10 premiers mois_annee selon le total des commandes
top_months = dataset.groupby('mois_annee')['Total Commandes'].sum().nlargest(10).index
dataset_top = dataset_top[dataset_top['mois_annee'].isin(top_months)]

# Créer un pivot pour heatmap
heatmap_data = dataset_top.pivot_table(
    index='mois_annee',
    columns='Country',
    values='Total Commandes',
    aggfunc='sum',
    fill_value=0
)

# Tracer la heatmap
plt.figure(figsize=(12,8))
sns.heatmap(heatmap_data, annot=True, fmt="g", cmap="YlGnBu")
plt.title('Heatmap des commandes par mois et par pays')
plt.xlabel('Pays')
plt.ylabel('Mois_Année')
plt.tight_layout()
plt.show()
