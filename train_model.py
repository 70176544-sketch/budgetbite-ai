"""Train BudgetBite AI models.

Model 1: Food category classification (TF-IDF + Logistic Regression)
Model 2: Fair-price prediction (Random Forest Regressor)

Run:  python train_model.py
Outputs: models/category_model.joblib
         models/price_model.joblib
         results/metrics.json   (real test results, never invented)
"""
import json
from pathlib import Path

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, mean_absolute_error, r2_score
from sklearn.model_selection import GroupShuffleSplit
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

BASE = Path(__file__).parent
df = pd.read_csv(BASE / "data" / "menu.csv")
print(f"Dataset rows: {len(df)}")
print(df["category"].value_counts().to_string())

# ---------- Model 1: category from description ----------
# Group split by description so the same menu text is not in train AND test
splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
train_idx, test_idx = next(splitter.split(df, groups=df["description"]))
X_text_train, X_text_test = df["description"].iloc[train_idx], df["description"].iloc[test_idx]
y_cat_train, y_cat_test = df["category"].iloc[train_idx], df["category"].iloc[test_idx]
category_model = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
    ("clf", LogisticRegression(max_iter=1000)),
])
category_model.fit(X_text_train, y_cat_train)
cat_pred = category_model.predict(X_text_test)
cat_accuracy = accuracy_score(y_cat_test, cat_pred)
cat_f1 = f1_score(y_cat_test, cat_pred, average="macro")
print(f"\nCategory model  accuracy={cat_accuracy:.3f}  macro-F1={cat_f1:.3f}")

# ---------- Model 2: fair price ----------
features = ["category", "portion_size", "serves_persons", "restaurant_type"]
X_train, X_test = df[features].iloc[train_idx], df[features].iloc[test_idx]
y_train, y_test = df["price_pkr"].iloc[train_idx], df["price_pkr"].iloc[test_idx]
price_model = Pipeline([
    ("prep", ColumnTransformer([
        ("cat", OneHotEncoder(handle_unknown="ignore"),
         ["category", "portion_size", "restaurant_type"]),
        ("num", "passthrough", ["serves_persons"]),
    ])),
    ("reg", RandomForestRegressor(n_estimators=200, random_state=42)),
])
price_model.fit(X_train, y_train)
price_pred = price_model.predict(X_test)
price_mae = mean_absolute_error(y_test, price_pred)
price_r2 = r2_score(y_test, price_pred)
print(f"Price model     MAE=Rs. {price_mae:.1f}  R2={price_r2:.3f}")

# ---------- Save ----------
(BASE / "models").mkdir(exist_ok=True)
(BASE / "results").mkdir(exist_ok=True)
joblib.dump(category_model, BASE / "models" / "category_model.joblib")
joblib.dump(price_model, BASE / "models" / "price_model.joblib")

metrics = {
    "dataset_rows": int(len(df)),
    "dataset_note": "Sample academic menu dataset. Prices are illustrative, not live.",
    "category_model": "TF-IDF + Logistic Regression",
    "category_test_accuracy": round(float(cat_accuracy), 4),
    "category_test_macro_f1": round(float(cat_f1), 4),
    "price_model": "Random Forest Regressor",
    "price_test_mae_pkr": round(float(price_mae), 2),
    "price_test_r2": round(float(price_r2), 4),
}
with open(BASE / "results" / "metrics.json", "w", encoding="utf-8") as f:
    json.dump(metrics, f, indent=2)
print("\nSaved models and results/metrics.json")
print(json.dumps(metrics, indent=2))
