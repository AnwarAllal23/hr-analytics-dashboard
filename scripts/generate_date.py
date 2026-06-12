import pandas as pd
from faker import Faker
import random

fake = Faker('fr_CA')

# Fixe le hasard — garantit les mêmes données à chaque exécution
random.seed(42)

# Clé = département, valeur = titres de poste possibles dans ce département
DEPARTMENTS = {
    'Ressources humaines': ['Conseiller RH', 'Coordinateur RH'],
    'Technologies de l\'information': ['Développeur', 'Analyste TI', 'Technicien support'],
    'Finance': ['Analyste financier', 'Comptable'],
    'Opérations': ['Coordonnateur', 'Agent administratif'],
}

def generate_employees(n=100):
    employees = []

    for i in range(1, n + 1):
        department = random.choice(list(DEPARTMENTS.keys()))
        job_title = random.choice(DEPARTMENTS[department])
        hire_date = fake.date_between(start_date='-10y', end_date='today')

        # weights=[85, 15] → 85% Actif, 15% Inactif, ce qui est réaliste
        status = random.choices(['Actif', 'Inactif'], weights=[85, 15])[0]

        employees.append({
            'employee_id': i,
            'first_name': fake.first_name(),
            'last_name': fake.last_name(),
            'department': department,
            'job_title': job_title,
            'hire_date': hire_date,
            'salary': random.randint(40000, 95000),
            'status': status,
        })

    # Convertit la liste de dictionnaires en tableau structuré (comme une table SQL)
    return pd.DataFrame(employees)



df = generate_employees(100)
# index=False = évite d'ajouter une colonne numérique automatique inutile
df.to_csv('data/raw/employees.csv', index=False)
print(f"{len(df)} employés générés → data/raw/employees.csv")