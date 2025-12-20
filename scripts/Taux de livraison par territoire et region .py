import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Copier le dataset Power BI
df = dataset.copy()

# Vérifier colonnes requises
# df doit contenir : 'Taux Commandes Livrées (%)', 'Region', 'Territory'

# Graphique en barres horizontales pour tous les territoires
plt.figure(figsize=(16,10))
sns.barplot(
    data=df, 
    y='Territory', 
    x='Taux Commandes Livrées (%)', 
    hue='Region', 
    dodge=False, 
    palette='viridis'
)

# Titres et labels
plt.title("Taux de Livraison par Territory et Region (%)", fontsize=16, fontweight='bold')
plt.xlabel("Taux de Livraison (%)", fontsize=14)
plt.ylabel("Territoire", fontsize=14)
plt.legend(title="Region", fontsize=10, title_fontsize=11, bbox_to_anchor=(1.02, 1), loc='upper left')

plt.tight_layout()
plt.show()
