import os
import pickle
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report

from careers import DOMAINS

BASE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE, "datasets")
MODEL_DIR = os.path.join(BASE, "models")
os.makedirs(MODEL_DIR, exist_ok=True)


def train_domain(domain_key):
    data_path = os.path.join(DATA_DIR, f"{domain_key}.csv")
    if not os.path.exists(data_path):
        print(f"[skip] {domain_key}: dataset not found. Run generate_datasets.py first.")
        return

    df = pd.read_csv(data_path)
    feature_cols = [c for c in df.columns if c != "Career"]
    X = df[feature_cols]
    y = df["Career"]

    encoder = LabelEncoder()
    y_encoded = encoder.fit_transform(y)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y_encoded, test_size=0.25, random_state=42, stratify=y_encoded
    )

    model = RandomForestClassifier(n_estimators=250, random_state=42, class_weight="balanced")
    model.fit(X_train, y_train)

    pred = model.predict(X_test)
    acc = round(accuracy_score(y_test, pred) * 100, 2)
    print(f"\n=== {domain_key} ({DOMAINS[domain_key]['label']}) ===")
    print("Accuracy:", acc, "%")
    print(classification_report(y_test, pred, target_names=encoder.classes_, zero_division=0))

    bundle = {"model": model, "features": feature_cols}
    with open(os.path.join(MODEL_DIR, f"{domain_key}_model.pkl"), "wb") as f:
        pickle.dump(bundle, f)
    with open(os.path.join(MODEL_DIR, f"{domain_key}_encoder.pkl"), "wb") as f:
        pickle.dump(encoder, f)

    return acc


if __name__ == "__main__":
    results = {}
    for key in DOMAINS:
        results[key] = train_domain(key)

    print("\n=== Summary ===")
    for key, acc in results.items():
        print(f"{key}: {acc}%")
    print(f"\nSaved models to {MODEL_DIR}/")
