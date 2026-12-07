"""
Generates a synthetic demonstration CSV dataset for each domain in careers.py.
Each row = one simulated student profile: CGPA + binary skill flags + binary
interest flags -> Career label. This mirrors the original single-domain
career_dataset.csv approach, just repeated per domain with domain-specific
feature columns.

NOTE: These are small, synthetic, demonstration datasets (same spirit as the
original project). For a real submission, replace with genuine survey /
placement data and re-run train_model.py, reporting the real metrics.
"""
import os
import random
import csv

from careers import DOMAINS, domain_skills

random.seed(42)
BASE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(BASE, "datasets")
os.makedirs(OUT_DIR, exist_ok=True)

ROWS_PER_CAREER = 14


def interest_slug(text):
    return "Interest_" + "".join(ch if ch.isalnum() else "_" for ch in text).strip("_")


def generate_domain_csv(domain_key):
    domain = DOMAINS[domain_key]
    skills = domain_skills(domain_key)
    interests = domain["interests"]
    careers = domain["careers"]

    feature_cols = ["CGPA"] + skills + [interest_slug(i) for i in interests]
    path = os.path.join(OUT_DIR, f"{domain_key}.csv")

    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(feature_cols + ["Career"])

        career_names = list(careers.keys())
        for idx, (career_name, info) in enumerate(careers.items()):
            required = set(info["skills"])
            primary_interest = interests[idx % len(interests)]

            for _ in range(ROWS_PER_CAREER):
                row = {}
                row["CGPA"] = round(random.uniform(6.0, 9.8), 1)

                for s in skills:
                    if s in required:
                        row[s] = 1 if random.random() < 0.88 else 0
                    else:
                        row[s] = 1 if random.random() < 0.06 else 0

                for i in interests:
                    slug = interest_slug(i)
                    if i == primary_interest:
                        row[slug] = 1 if random.random() < 0.85 else 0
                    else:
                        row[slug] = 1 if random.random() < 0.08 else 0

                writer.writerow([row[c] for c in feature_cols] + [career_name])

    print(f"Wrote {path} ({len(career_names) * ROWS_PER_CAREER} rows, {len(feature_cols)} features)")


if __name__ == "__main__":
    for key in DOMAINS:
        generate_domain_csv(key)
