# Projets Data – Youness Nid Mansour

## 1. Analyse des ventes d'un fast-food (Python + SQL + Power BI)
Dossier `analyse_ventes/`
1. `python generer_donnees.py` : crée `data/ventes_brutes.csv` (≈48 000 lignes, **données simulées**, avec doublons, valeurs manquantes et erreurs de casse volontaires).
2. `python nettoyage_analyse.py` : nettoyage (Pandas), indicateurs clés, 4 graphiques dans `figures/`, puis les 5 requêtes de `sql/requetes.sql`.
3. `sql/requetes.sql` : agrégations, sous-requêtes, CTE et fonction fenêtre (LAG). Pour MySQL : importer `data/ventes_propres.csv` dans une table `ventes`.
4. Power BI : importer `data/ventes_propres.csv`, puis voir `POWER_BI.md`.

## 2. Détection de spam avec Naive Bayes (Python)
Dossier `detection_spam/` : placer `spam.csv` dans le dossier puis `python spam_naive_bayes.py`
(nettoyage du texte, TF-IDF, MultinomialNB, accuracy/précision/rappel/F1, matrice de confusion, mots les plus indicatifs de spam).
Le script n'a été testé que sur un faux fichier de même format : les vrais scores seront ceux que TU obtiens avec ton spam.csv.
