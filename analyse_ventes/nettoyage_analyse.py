import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs("figures", exist_ok=True)

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# 1) Chargement et nettoyage
df = pd.read_csv("data/ventes_brutes.csv", parse_dates=["date"])
print("Lignes brutes :", len(df), "| doublons :", df.duplicated().sum())
print("Valeurs manquantes :\n", df.isna().sum()[lambda s: s > 0])

df = df.drop_duplicates()
df["ville"] = df["ville"].str.strip().str.capitalize()
df["mode"] = df["mode"].fillna("Inconnu")
df["ca"] = df["prix_unitaire"] * df["quantite"]
df["marge"] = (df["prix_unitaire"] - df["cout_unitaire"]) * df["quantite"]
df["mois"] = df["date"].dt.to_period("M").astype(str)
df["jour_semaine"] = df["date"].dt.day_name()
df.to_csv("data/ventes_propres.csv", index=False)

# 2) Indicateurs clés
nb_cmd = df["id_commande"].nunique()
print(f"\nCA total : {df.ca.sum():,.0f} MAD | Marge : {df.marge.sum():,.0f} MAD "
      f"({df.marge.sum()/df.ca.sum():.1%}) | Commandes : {nb_cmd:,} | "
      f"Panier moyen : {df.ca.sum()/nb_cmd:.1f} MAD")

# 3) Graphiques
def save(fig, name):
    fig.tight_layout()
    fig.savefig(f"figures/{name}.png", dpi=130)

fig, ax = plt.subplots(figsize=(8, 4))
df.groupby("mois").ca.sum().plot(marker="o", ax=ax)
ax.set_title("Chiffre d'affaires mensuel (MAD)")
ax.set_xlabel("")
plt.xticks(rotation=45)
save(fig, "ca_mensuel")

fig, ax = plt.subplots(figsize=(8, 4))
df.groupby("produit").marge.sum().sort_values().plot.barh(ax=ax)
ax.set_title("Marge par produit (MAD)")
save(fig, "marge_produit")

fig, ax = plt.subplots(figsize=(8, 4))
df.groupby("heure").id_commande.nunique().plot.bar(ax=ax)
ax.set_title("Commandes par heure")
save(fig, "commandes_heure")

ordre = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
fig, ax = plt.subplots(figsize=(8, 4))
df.groupby("jour_semaine").ca.sum().reindex(ordre).plot.bar(ax=ax)
ax.set_title("CA par jour de la semaine (MAD)")
save(fig, "ca_jour_semaine")

# 4) Analyse SQL (SQLite ; requêtes compatibles MySQL)
con = sqlite3.connect(":memory:")
df.to_sql("ventes", con, index=False)

requetes = {
    "Q1. CA, marge et panier moyen par ville": """
        SELECT ville, ROUND(SUM(prix_unitaire*quantite)) AS ca,
               ROUND(SUM((prix_unitaire-cout_unitaire)*quantite)) AS marge,
               ROUND(SUM(prix_unitaire*quantite)*1.0/COUNT(DISTINCT id_commande),1) AS panier_moyen
        FROM ventes GROUP BY ville ORDER BY ca DESC""",
    "Q2. Top 5 produits par marge": """
        SELECT produit, SUM(quantite) AS unites,
               ROUND(SUM((prix_unitaire-cout_unitaire)*quantite)) AS marge
        FROM ventes GROUP BY produit ORDER BY marge DESC LIMIT 5""",
    "Q3. Evolution mensuelle du CA (variation vs mois precedent)": """
        WITH m AS (SELECT mois, SUM(prix_unitaire*quantite) AS ca FROM ventes GROUP BY mois)
        SELECT mois, ROUND(ca) AS ca,
               ROUND((ca - LAG(ca) OVER (ORDER BY mois))*100.0/LAG(ca) OVER (ORDER BY mois),1) AS var_pct
        FROM m ORDER BY mois""",
    "Q4. Repartition des commandes par mode": """
        SELECT mode, COUNT(DISTINCT id_commande) AS commandes,
               ROUND(COUNT(DISTINCT id_commande)*100.0/(SELECT COUNT(DISTINCT id_commande) FROM ventes),1) AS part_pct
        FROM ventes GROUP BY mode ORDER BY commandes DESC""",
    "Q5. Heures de pointe (top 3)": """
        SELECT heure, COUNT(DISTINCT id_commande) AS commandes
        FROM ventes GROUP BY heure ORDER BY commandes DESC LIMIT 3""",
}
for titre, sql in requetes.items():
    print("\n--", titre)
    print(pd.read_sql(sql, con).to_string(index=False))

# 5) Affichage des graphiques (ferme une fenêtre pour voir la suivante)
plt.show()