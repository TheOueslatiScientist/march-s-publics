import pandas as pd

df = pd.read_csv('data/processed/decp_clean.csv')

# Stats de base
print("Montant total des marchés :", df['montant'].sum() / 1e9, "milliards €")
print("Montant moyen :", df['montant'].mean().round(2), "€")
print("Montant médian :", df['montant'].median().round(2), "€")

# Répartition par procédure
print("\nRépartition par procédure :")
print(df['procedure'].value_counts())
print("\nValeurs extrêmes :")
print(df['montant'].describe())
print("\nTop 5 montants :")
print(df.nlargest(5, 'montant')[['objet', 'montant']])

# Filtrer les valeurs aberrantes
df_clean = df[df['montant'] < 50_000_000]
print("Marchés après filtre :", len(df_clean))
print("Montant total :", df_clean['montant'].sum() / 1e9, "milliards €")
print("Montant moyen :", df_clean['montant'].mean().round(2), "€")

# Analyse par secteur (2 premiers chiffres du CPV)
df_clean = df_clean.copy()
df_clean['secteur_cpv'] = df_clean['codeCPV'].str[:2]

top_secteurs = df_clean.groupby('secteur_cpv')['montant'].sum().sort_values(ascending=False).head(10)
print("\nTop 10 secteurs par montant :")
print(top_secteurs / 1e6)

# Sauvegarder le df nettoyé avec la colonne secteur
df_clean.to_csv('data/processed/decp_analyse.csv', index=False)
print("Analyse sauvegardée !")