"""Génère un jeu de données SIMULÉ de ventes d'un fast-food (12 mois).
Les données sont fictives : à mentionner dans le CV ("données simulées")."""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))  # travaille toujours depuis le dossier du script
for d in ("data","figures"): os.makedirs(d, exist_ok=True)

import numpy as np, pandas as pd
rng = np.random.default_rng(42)

produits = pd.DataFrame({
    "produit": ["Crusty Poulet","Crusty Boeuf","Tacos","Burger","Sandwich Thon","Frites","Boisson","Dessert","Salade","Menu Enfant"],
    "categorie": ["Sandwich","Sandwich","Plat","Plat","Sandwich","Accompagnement","Boisson","Dessert","Plat","Menu"],
    "prix": [35,40,45,38,30,15,12,18,28,32],
    "cout": [15,18,20,16,13,5,3,7,12,14],
})
dates = pd.date_range("2025-01-01","2025-12-31")
villes = {"Rabat":0.4,"Harhoura":0.35,"Temara":0.25}
modes = {"Sur place":0.45,"A emporter":0.35,"Livraison":0.20}
rows = []
oid = 1
for d in dates:
    base = 55 + (12 if d.weekday() >= 4 else 0) + (20 if d.month in (6,7,8) else 0)
    for _ in range(rng.poisson(base)):
        ville = rng.choice(list(villes), p=list(villes.values()))
        mode = rng.choice(list(modes), p=list(modes.values()))
        heure = int(np.clip(rng.normal(14 if rng.random()<.55 else 20, 2.2), 11, 23))
        for idx in rng.choice(len(produits), size=rng.integers(1,4), replace=False):
            p = produits.iloc[idx]
            rows.append((oid, d.date(), heure, ville, mode, p.produit, p.categorie, p.prix, p.cout, int(rng.integers(1,3))))
        oid += 1
df = pd.DataFrame(rows, columns=["id_commande","date","heure","ville","mode","produit","categorie","prix_unitaire","cout_unitaire","quantite"])
# Qualité des données : on injecte quelques anomalies à nettoyer ensuite
idx = rng.choice(len(df), 150, replace=False)
df.loc[idx[:60],"ville"] = df.loc[idx[:60],"ville"].str.lower()
df.loc[idx[60:100],"mode"] = None
df = pd.concat([df, df.sample(40, random_state=1)])  # doublons
df.to_csv("data/ventes_brutes.csv", index=False)
print(df.shape)
