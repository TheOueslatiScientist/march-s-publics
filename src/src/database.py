import pandas as pd
import sqlite3

df = pd.read_csv('data/processed/decp_analyse.csv')

conn = sqlite3.connect('data/processed/marches.db')
df.to_sql('marches', conn, if_exists='replace', index=False)
print("Base créée :", len(df), "lignes")

query = """
SELECT secteur_cpv, 
       COUNT(*) as nb_marches,
       ROUND(SUM(montant)/1000000, 1) as montant_total_M
FROM marches
GROUP BY secteur_cpv
ORDER BY montant_total_M DESC
LIMIT 10
"""
result = pd.read_sql(query, conn)
print(result)

query2 = """
SELECT procedure,
       COUNT(*) as nb_marches,
       ROUND(AVG(montant), 0) as montant_moyen,
       ROUND(SUM(montant)/1000000, 1) as total_M
FROM marches
GROUP BY procedure
ORDER BY nb_marches DESC
"""
result2 = pd.read_sql(query2, conn)
print(result2)
conn.close()