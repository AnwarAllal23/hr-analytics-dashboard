-- 1. Nombre d'employés par département
SELECT 
    department,
    COUNT(*) AS nb_employes
FROM employees
GROUP BY department
ORDER BY nb_employes DESC;

-- 2. Salaire moyen par département
SELECT 
    department,
    ROUND(AVG(salary), 2) AS salaire_moyen
FROM employees
GROUP BY department
ORDER BY salaire_moyen DESC;

-- 3. Répartition actifs vs inactifs
SELECT 
    status,
    COUNT(*) AS nb_employes
FROM employees
GROUP BY status;

-- 4. Employés embauchés par année
SELECT 
    STRFTIME('%Y', hire_date) AS annee,
    COUNT(*) AS nb_embauches
FROM employees
GROUP BY annee
ORDER BY annee;

-- 5. Contrôle qualité — salaires anormaux
SELECT *
FROM employees
WHERE salary < 40000 OR salary > 95000;