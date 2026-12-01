import json
import pandas as pd

with open('data/raw/decp-2024.json', 'r') as f:
    data = json.load(f)

liste_marches = data['marches']['marche']
df = pd.DataFrame(liste_marches)

print(df.shape)
print(df.columns.tolist())

# Garder seulement les colonnes utiles
colonnes = ['id', 'objet', 'codeCPV', 'procedure', 'montant', 
            'dateNotification', 'offresRecues', 'dureeMois', 
            'acheteur', 'titulaires', 'lieuExecution']

df = df[colonnes]

# Convertir les types
df['montant'] = pd.to_numeric(df['montant'], errors='coerce')
df['dateNotification'] = pd.to_datetime(df['dateNotification'], errors='coerce')
df['offresRecues'] = pd.to_numeric(df['offresRecues'], errors='coerce')

print(df.dtypes)
print(df.isnull().sum())

df.to_csv('data/processed/decp_clean.csv', index=False)
print("Fichier sauvegardé !")