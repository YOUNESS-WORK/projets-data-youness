-- Q1. CA, marge et panier moyen par ville
SELECT ville, ROUND(SUM(prix_unitaire*quantite)) AS ca, ROUND(SUM((prix_unitaire-cout_unitaire)*quantite)) AS marge,
       ROUND(SUM(prix_unitaire*quantite)*1.0/COUNT(DISTINCT id_commande),1) AS panier_moyen
FROM ventes GROUP BY ville ORDER BY ca DESC;

-- Q2. Top 5 produits par marge
SELECT produit, SUM(quantite) AS unites, ROUND(SUM((prix_unitaire-cout_unitaire)*quantite)) AS marge
FROM ventes GROUP BY produit ORDER BY marge DESC LIMIT 5;

-- Q3. Évolution mensuelle du CA avec variation vs mois précédent (fonction fenêtre)
WITH m AS (SELECT mois, SUM(prix_unitaire*quantite) AS ca FROM ventes GROUP BY mois)
SELECT mois, ROUND(ca) AS ca, ROUND((ca - LAG(ca) OVER (ORDER BY mois))*100.0/LAG(ca) OVER (ORDER BY mois),1) AS var_pct
FROM m ORDER BY mois;

-- Q4. Répartition des commandes par mode de consommation
SELECT mode, COUNT(DISTINCT id_commande) AS commandes,
       ROUND(COUNT(DISTINCT id_commande)*100.0/(SELECT COUNT(DISTINCT id_commande) FROM ventes),1) AS part_pct
FROM ventes GROUP BY mode ORDER BY commandes DESC;

-- Q5. Heures de pointe (top 3)
SELECT heure, COUNT(DISTINCT id_commande) AS commandes FROM ventes GROUP BY heure ORDER BY commandes DESC LIMIT 3;
