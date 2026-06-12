import pandas as pd
import sqlite3

# Lecture du CSV généré à l'étape précédente
df = pd.read_csv('data/raw/employees.csv')

# Connexion à SQLite : crée le fichier .db s'il n'existe pas encore
conn = sqlite3.connect('data/db/hr_database.db')

# Charge le DataFrame dans une table SQL appelée "employees"
# if_exists='replace' → recrée la table si elle existe déjà
df.to_sql('employees', conn, if_exists='replace', index=False)

print(f"{len(df)} employés chargés dans hr_database.db")

conn.close()