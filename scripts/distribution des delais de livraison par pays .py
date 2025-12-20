import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Calculer les délais
df = dataset.copy()
df['OrderDate'] = pd.to_datetime(df['OrderDate'], errors='coerce')
df['ShippedDate'] = pd.to_datetime(df['ShippedDate'], errors='coerce')
df['DelayDays'] = (df['ShippedDate'] - df['OrderDate']).dt.days

# Nettoyer
df_clean = df[df['DelayDays'].notna() & (df['DelayDays'] >= 0)]

# Top 10 pays
top_countries = df_clean['Country'].value_counts().head(10).index
df_filtered = df_clean[df_clean['Country'].isin(top_countries)]

# Palette personnalisée
custom_colors = ['#FF5733', '#33FF57', '#3357FF', '#FFC300', '#8E44AD',
                 '#1ABC9C', '#E67E22', '#2C3E50', '#D35400', '#7F8C8D']

# Visualisation
plt.figure(figsize=(14, 8))
sns.boxplot(data=df_filtered, x='Country', y='DelayDays', palette=custom_colors)
plt.title('Distribution des Délais de Livraison par Pays', fontsize=16, fontweight='bold')
plt.xlabel('Pays', fontsize=12)
plt.ylabel('Délai (jours)', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.show()
