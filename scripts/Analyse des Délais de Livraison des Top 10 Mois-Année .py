import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = dataset.copy()

# Convertir les dates
df['OrderDate'] = pd.to_datetime(df['OrderDate'], errors='coerce')
df['ShippedDate'] = pd.to_datetime(df['ShippedDate'], errors='coerce')

# Calculer le délai
df['DelayDays'] = (df['ShippedDate'] - df['OrderDate']).dt.days

# Nettoyer
df_clean = df[df['DelayDays'].notna() & (df['DelayDays'] >= 0)]

# Top 10 mois_annee selon le nombre de commandes
top10 = df_clean['mois_annee'].value_counts().head(10).index
df_top = df_clean[df_clean['mois_annee'].isin(top10)]

df_top['mois_annee'] = pd.Categorical(df_top['mois_annee'],
                                      categories=sorted(top10),
                                      ordered=True)

# Palette couleurs (10 couleurs)
custom_colors = ['#FF5733', '#33FF57', '#3357FF', '#FFC300', '#8E44AD',
                 '#1ABC9C', '#E67E22', '#2C3E50', '#D35400', '#7F8C8D']

# Visualisation
plt.figure(figsize=(16, 8))
sns.violinplot(data=df_top, x='mois_annee', y='DelayDays',
               palette=custom_colors, inner='quartile')

plt.title('Distribution des Délais de Livraison – Top 10 Mois-Année', fontsize=16, fontweight='bold')
plt.xlabel('Mois - Année')
plt.ylabel('Délai (jours)')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()
