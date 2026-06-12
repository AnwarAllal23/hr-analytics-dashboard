# HR Analytics Dashboard

Pipeline d'analyse RH fictif démontrant la préparation de données avec Python et SQL,
et la visualisation avec Metabase.

## Aperçu

![Dashboard RH](docs/screenshots/dashboard.png)

## Objectif

Ce projet simule un pipeline complet de données RH, de la génération des données
jusqu'à la visualisation dans un dashboard interactif.

Il couvre les étapes suivantes :
- Génération de données fictives réalistes avec Python
- Stockage dans une base de données relationnelle SQLite
- Requêtes analytiques SQL pour produire des rapports RH
- Contrôles de qualité des données
- Visualisation des résultats dans Metabase

## Technologies utilisées

| Outil | Rôle |
|---|---|
| Python 3 | Génération et chargement des données |
| Faker | Génération de noms et dates fictifs réalistes |
| pandas | Manipulation des données et export CSV |
| SQLite | Base de données relationnelle locale |
| SQL | Requêtes analytiques et contrôles qualité |
| Metabase | Visualisation et dashboard interactif |

## Structure du projet

```
hr-analytics-dashboard/
│
├── data/
│   ├── raw/               # Données générées (CSV)
│   └── db/                # Base de données SQLite
│
├── scripts/
│   ├── generate_data.py   # Génération des données fictives
│   └── load_to_db.py      # Chargement CSV → SQLite
│
├── sql/
│   └── queries.sql        # Requêtes analytiques et contrôles qualité
│
├── docs/
│   └── screenshots/       # Captures du dashboard Metabase
│
└── README.md
```

## Lancer le projet

### Prérequis

- Python 3
- Java (pour Metabase)

### Installation des dépendances Python

```bash
pip3 install faker pandas
```

### Étape 1 — Générer les données fictives

```bash
python3 scripts/generate_data.py
```

Génère 100 employés fictifs avec noms québécois, département, titre de poste,
date d'embauche, salaire et statut. Résultat : `data/raw/employees.csv`.

### Étape 2 — Charger dans SQLite

```bash
python3 scripts/load_to_db.py
```

Lit le CSV et crée la table `employees` dans `data/db/hr_database.db`.

### Étape 3 — Lancer Metabase

```bash
java -jar metabase.jar
```

Ouvrir [http://localhost:3000](http://localhost:3000), connecter la base de données :
Chemin : data/db/hr_database.db

## Données

### Structure de la table `employees`

| Colonne | Type | Description |
|---|---|---|
| employee_id | INTEGER | Identifiant unique |
| first_name | TEXT | Prénom |
| last_name | TEXT | Nom de famille |
| department | TEXT | Département |
| job_title | TEXT | Titre de poste |
| hire_date | DATE | Date d'embauche |
| salary | INTEGER | Salaire annuel |
| status | TEXT | Actif ou Inactif |

### Départements et titres de poste

| Département | Titres de poste |
|---|---|
| Ressources humaines | Conseiller RH, Coordinateur RH |
| Technologies de l'information | Développeur, Analyste TI, Technicien support |
| Finance | Analyste financier, Comptable |
| Opérations | Coordonnateur, Agent administratif |

## Requêtes SQL

Toutes les requêtes sont dans `sql/queries.sql`.

### 1. Nombre d'employés par département
```sql
SELECT department, COUNT(*) AS nb_employes
FROM employees
GROUP BY department
ORDER BY nb_employes DESC;
```

### 2. Salaire moyen par département
```sql
SELECT department, ROUND(AVG(salary), 2) AS salaire_moyen
FROM employees
GROUP BY department
ORDER BY salaire_moyen DESC;
```

### 3. Répartition Actifs vs Inactifs
```sql
SELECT status, COUNT(*) AS nb_employes
FROM employees
GROUP BY status;
```

### 4. Embauches par année
```sql
SELECT STRFTIME('%Y', hire_date) AS annee, COUNT(*) AS nb_embauches
FROM employees
GROUP BY annee
ORDER BY annee;
```

### 5. Contrôle qualité — salaires anormaux
```sql
SELECT *
FROM employees
WHERE salary < 40000 OR salary > 95000;
```

## Visualisations

| Graphique | Type | Résultat |
|---|---|---|
| Employés par département | Histogramme | Finance 28, RH 26, TI 25, Ops 21 |
| Salaire moyen par département | Histogramme | TI le plus élevé à 70 314 $ |
| Répartition Actifs vs Inactifs | Camembert | 77% actifs, 23% inactifs |
| Embauches par année | Courbe | Tendance sur 10 ans |
| Contrôle qualité — salaires anormaux | Table | Aucune anomalie détectée |

## Compétences démontrées

- Génération et manipulation de données avec Python
- Modélisation et chargement dans une base de données relationnelle
- Rédaction de requêtes SQL analytiques
- Contrôle qualité des données
- Création d'un dashboard de visualisation interactif
- Documentation technique
