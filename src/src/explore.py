import json

with open('data/raw/decp-2024.json', 'r') as f:
    data = json.load(f)

marches = data['marches']
liste_marches = marches['marche']
print("Type :", type(liste_marches))
print("Nombre :", len(liste_marches))
print("Premier :", liste_marches[0])