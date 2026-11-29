# Dashboard Power BI (à construire toi-même, ~1 heure)

## 1. Import
Obtenir les données > Texte/CSV > `data/ventes_propres.csv` > Transformer : vérifier les types (date = Date, prix/quantité = nombre).

## 2. Mesures DAX (Nouvelle mesure)
```
CA = SUMX(ventes, ventes[prix_unitaire] * ventes[quantite])
Marge = SUMX(ventes, (ventes[prix_unitaire] - ventes[cout_unitaire]) * ventes[quantite])
Taux de marge = DIVIDE([Marge], [CA])
Nb commandes = DISTINCTCOUNT(ventes[id_commande])
Panier moyen = DIVIDE([CA], [Nb commandes])
CA mois précédent = CALCULATE([CA], DATEADD(ventes[date], -1, MONTH))
Variation CA % = DIVIDE([CA] - [CA mois précédent], [CA mois précédent])
```

## 3. Visuels de la page 1
- 4 cartes : CA, Marge, Nb commandes, Panier moyen
- Courbe : CA par mois (axe = date, hiérarchie mois)
- Barres : Marge par produit
- Colonnes : Nb commandes par heure
- Anneau : commandes par mode (Sur place / A emporter / Livraison)
- Segments (filtres) : ville, catégorie, mois

## 4. Finition
Titre, couleurs cohérentes, infobulles. Exporter en .pbix et en PDF, ajouter une capture d'écran au GitHub.
