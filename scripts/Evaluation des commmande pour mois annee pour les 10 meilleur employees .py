import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = dataset.copy()

# Obtenir le TOP 10 des employés
employee_totals = df.groupby('Nom')['Total Commandes'].sum().reset_index()
top10_employees = employee_totals.nlargest(10, 'Total Commandes')['Nom'].tolist()

# Filtrer pour TOP 10
df_filtered = df[df['Nom'].isin(top10_employees)].copy()

# Agréger par Mois/Année et Employé
grouped = df_filtered.groupby(['mois_annee', 'Nom'])['Total Commandes'].sum().reset_index()

# Créer un pivot
pivot = grouped.pivot_table(
    values='Total Commandes',
    index='mois_annee',
    columns='Nom',
    aggfunc='sum',
    fill_value=0
)

# Créer le graphique en lignes
fig, ax = plt.subplots(figsize=(20, 10))

# Tracer les lignes
for column in pivot.columns:
    ax.plot(pivot.index, pivot[column], marker='o', linewidth=2, label=column, markersize=5)

# Personnaliser
ax.set_title('Top 10 Employés - Évolution Total Commandes par Mois/Année', 
             fontsize=18, fontweight='bold', pad=20)
ax.set_xlabel('Mois/Année', fontsize=14, fontweight='bold')
ax.set_ylabel('Total Commandes', fontsize=14, fontweight='bold')

# Rotation des labels
plt.xticks(rotation=45, ha='right', fontsize=10)
plt.yticks(fontsize=11)


ax.legend(title='Employé (Top 10)', bbox_to_anchor=(1.01, 1), loc='upper left', 
          fontsize=10, title_fontsize=11, frameon=True, shadow=True)

# Grille
ax.grid(True, alpha=0.3, linestyle='--')

plt.tight_layout()
plt.show()