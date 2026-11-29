"""Détection de spam avec Naive Bayes.
Dataset : spam.csv (SMS Spam Collection, colonnes v1 = label, v2 = message), à placer dans ce dossier."""
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
if not os.path.exists("spam.csv"):
    sys.exit("spam.csv introuvable : copie ton fichier spam.csv dans le dossier detection_spam, puis relance.")

import re, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, ConfusionMatrixDisplay

# 1) Chargement
df = pd.read_csv("spam.csv", encoding="latin-1")[["v1","v2"]]
df.columns = ["label","message"]
df = df.drop_duplicates()
df["y"] = (df["label"] == "spam").astype(int)
print(df["label"].value_counts(normalize=True).round(3))

# 2) Prétraitement
def nettoyer(t):
    t = t.lower()
    t = re.sub(r"http\S+|www\.\S+", " url ", t)
    t = re.sub(r"\d+", " nombre ", t)
    return re.sub(r"[^a-z\s]", " ", t)
df["clean"] = df["message"].apply(nettoyer)

# 3) Entraînement
X_tr, X_te, y_tr, y_te = train_test_split(df["clean"], df["y"], test_size=0.2, stratify=df["y"], random_state=42)
model = Pipeline([("tfidf", TfidfVectorizer(stop_words="english", ngram_range=(1,2), min_df=2)),
                  ("nb", MultinomialNB(alpha=0.1))]).fit(X_tr, y_tr)

# 4) Évaluation
pred = model.predict(X_te)
print(f"Accuracy {accuracy_score(y_te,pred):.3f} | Precision {precision_score(y_te,pred):.3f} | "
      f"Recall {recall_score(y_te,pred):.3f} | F1 {f1_score(y_te,pred):.3f}")
ConfusionMatrixDisplay(confusion_matrix(y_te, pred), display_labels=["ham","spam"]).plot(cmap="Blues")
plt.title("Matrice de confusion"); plt.savefig("matrice_confusion.png", dpi=130, bbox_inches="tight")

# 5) Mots les plus indicatifs de spam
vec, nb = model.named_steps["tfidf"], model.named_steps["nb"]
diff = nb.feature_log_prob_[1] - nb.feature_log_prob_[0]
mots = pd.Series(diff, index=vec.get_feature_names_out()).sort_values(ascending=False)
print("\nTop mots spam :", ", ".join(mots.head(10).index))

# 6) Test sur de nouveaux messages
for m in ["WINNER!! You won a free prize, call 0800 now", "Are we still meeting for lunch tomorrow?"]:
    print(f"{'SPAM' if model.predict([nettoyer(m)])[0] else 'HAM '} <- {m}")
