import pandas as pd
import matplotlib.pyplot as plt

# Copier le dataset Power BI
df = dataset.copy()


# Calculer le total commandes par employé
employee_totals = df.groupby('Nom')['Total Commandes'].sum().reset_index()
top10_employees = employee_totals.nlargest(10, 'Total Commandes')['Nom'].tolist()

# Calculer le total commandes par pays
country_totals = df.groupby('Country')['Total Commandes'].sum().reset_index()
top10_countries = country_totals.nlargest(10, 'Total Commandes')['Country'].tolist()

# Filtrer dataset pour top 10 employés et top 10 pays
df_filtered = df[(df['Nom'].isin(top10_employees)) & (df['Country'].isin(top10_countries))].copy()

# Agrégation : total commandes par employé et par pays
grouped = df_filtered.groupby(['Nom', 'Country'])['Total Commandes'].sum().reset_index()

# Pivot pour visualisation
pivot = grouped.pivot_table(
    values='Total Commandes',
    index='Nom',
    columns='Country',
    aggfunc='sum',
    fill_value=0
)

# Graphique
fig, ax = plt.subplots(figsize=(18, 10))
pivot.plot(kind='barh', ax=ax)


ax.set_title("Top 10 Employés et Top 10 Pays - Performance par Pays de Destination", fontsize=18, fontweight='bold', pad=20)
ax.set_xlabel("Total Commandes", fontsize=14)
ax.set_ylabel("Employés", fontsize=14)


plt.legend(title="Pays", fontsize=10, title_fontsize=11, bbox_to_anchor=(1.02, 1), loc='upper left')


plt.tight_layout()
plt.grid(axis='x', linestyle='--', alpha=0.3)

plt.show()
