import os
import re
import pickle
import tempfile
import pandas as pd
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from pypdf import PdfReader

from careers import DOMAINS, domain_skills, all_domains_summary

load_dotenv()

app = Flask(__name__)
CORS(app)

BASE = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE, "models")

# ---------------------------------------------------------------------
# Load one trained model + label encoder per domain at startup.
# MODELS[domain_key] = {"model":..., "features":[...], "encoder":...}
# ---------------------------------------------------------------------
MODELS = {}
for key in DOMAINS:
    model_path = os.path.join(MODEL_DIR, f"{key}_model.pkl")
    encoder_path = os.path.join(MODEL_DIR, f"{key}_encoder.pkl")
    if os.path.exists(model_path) and os.path.exists(encoder_path):
        with open(model_path, "rb") as f:
            bundle = pickle.load(f)
        with open(encoder_path, "rb") as f:
            encoder = pickle.load(f)
        MODELS[key] = {"model": bundle["model"], "features": bundle["features"], "encoder": encoder}

# Build a global skill-alias map (lowercase phrase -> canonical skill) across ALL domains,
# so the resume analyzer and skill chip UI can recognize skills from any domain.
SKILL_ALIASES = {}
for dkey, dval in DOMAINS.items():
    for skill in domain_skills(dkey):
        SKILL_ALIASES.setdefault(skill.lower(), skill)
# A few extra common synonyms
SKILL_ALIASES.update({
    "ms office": "MS Office",
    "power bi": "Power BI",
    "node": "Node.js",
    "html/css": "HTML",
})


def normalize_skills(items):
    out = []
    for item in items or []:
        key = str(item).strip().lower()
        value = SKILL_ALIASES.get(key, str(item).strip())
        if value and value not in out:
            out.append(value)
    return out


def interest_slug(text):
    return "Interest_" + "".join(ch if ch.isalnum() else "_" for ch in text).strip("_")


def require_domain(domain_key):
    if domain_key not in DOMAINS:
        return None
    return DOMAINS[domain_key]


def build_features(domain_key, data):
    """Build the feature vector for a given domain's trained model."""
    bundle = MODELS.get(domain_key)
    if not bundle:
        raise ValueError(f"No trained model for domain '{domain_key}'")

    feature_cols = bundle["features"]
    skills = {s.lower() for s in normalize_skills(data.get("skills", []))}
    interests_raw = {str(x).strip() for x in data.get("interests", [])}

    values = {}
    for col in feature_cols:
        if col == "CGPA":
            values[col] = float(data.get("cgpa", 7))
        elif col.startswith("Interest_"):
            # match if any provided interest maps to this slug
            values[col] = int(any(interest_slug(i) == col for i in interests_raw))
        else:
            values[col] = int(col.lower() in skills)
    return values


def career_predictions(domain_key, data):
    bundle = MODELS[domain_key]
    values = build_features(domain_key, data)
    X = pd.DataFrame([[values[c] for c in bundle["features"]]], columns=bundle["features"])
    probs = bundle["model"].predict_proba(X)[0]
    ranked = sorted(zip(bundle["encoder"].classes_, probs), key=lambda x: x[1], reverse=True)
    return [{"career": c, "score": round(float(p) * 100, 1)} for c, p in ranked[:5]]


def skill_gap(domain_key, career, current):
    required = DOMAINS[domain_key]["careers"][career]["skills"]
    current_norm = {x.lower() for x in normalize_skills(current)}
    missing = [s for s in required if s.lower() not in current_norm]
    present = [s for s in required if s.lower() in current_norm]
    readiness = round((len(present) / len(required)) * 100) if required else 0
    return {"required": required, "present": present, "missing": missing, "readiness": readiness}


# ---------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------

@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "project": "Multi-Domain Career Nova AI", "domains_loaded": list(MODELS.keys())})


@app.get("/api/domains")
def domains():
    """Step 1 of the flow: list all domains with their interest options + skill list."""
    out = []
    for key, val in DOMAINS.items():
        out.append({
            "key": key,
            "label": val["label"],
            "interests": val["interests"],
            "skills": domain_skills(key),
            "careers": list(val["careers"].keys()),
        })
    return jsonify(out)


@app.post("/api/predict")
def predict():
    data = request.get_json(force=True)
    domain_key = data.get("domain")
    if not require_domain(domain_key):
        return jsonify({"error": "Provide a valid 'domain'. See /api/domains."}), 400
    if domain_key not in MODELS:
        return jsonify({"error": f"No trained model available for domain '{domain_key}'"}), 400

    predictions = career_predictions(domain_key, data)
    top = predictions[0]["career"]
    gap = skill_gap(domain_key, top, data.get("skills", []))
    return jsonify({"domain": domain_key, "predictions": predictions, "career": top, "skill_gap": gap})


@app.post("/api/skill-gap")
def gap():
    data = request.get_json(force=True)
    domain_key = data.get("domain")
    career = data.get("career")
    if not require_domain(domain_key):
        return jsonify({"error": "Invalid domain"}), 400
    if career not in DOMAINS[domain_key]["careers"]:
        return jsonify({"error": "Invalid career for this domain"}), 400
    return jsonify(skill_gap(domain_key, career, data.get("skills", [])))


@app.get("/api/careers/<domain_key>")
def careers_in_domain(domain_key):
    if not require_domain(domain_key):
        return jsonify({"error": "Invalid domain"}), 404
    return jsonify([
        {"career": name, "skills": value["skills"]}
        for name, value in DOMAINS[domain_key]["careers"].items()
    ])


@app.get("/api/roadmap/<domain_key>/<path:career>")
def roadmap(domain_key, career):
    if not require_domain(domain_key) or career not in DOMAINS[domain_key]["careers"]:
        return jsonify({"error": "Career not found in this domain"}), 404
    return jsonify({"domain": domain_key, "career": career, "roadmap": [
        {"phase": phase, "skills": skills}
        for phase, skills in DOMAINS[domain_key]["careers"][career]["roadmap"]
    ]})


@app.get("/api/recommendations/<domain_key>/<path:career>")
def recommendations(domain_key, career):
    if not require_domain(domain_key) or career not in DOMAINS[domain_key]["careers"]:
        return jsonify({"error": "Career not found in this domain"}), 404
    c = DOMAINS[domain_key]["careers"][career]
    return jsonify({"courses": c["courses"], "jobs": c["jobs"]})


@app.post("/api/resume/analyze")
def resume_analyze():
    if "resume" not in request.files:
        return jsonify({"error": "Upload a PDF resume using field name 'resume'"}), 400

    file = request.files["resume"]
    if not file.filename.lower().endswith(".pdf"):
        return jsonify({"error": "Only PDF files are supported"}), 400

    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
    try:
        file.save(tmp.name)
        reader = PdfReader(tmp.name)
        text = "\n".join(page.extract_text() or "" for page in reader.pages)
    finally:
        try:
            os.unlink(tmp.name)
        except OSError:
            pass

    low = text.lower()
    found = []
    for alias, canonical in SKILL_ALIASES.items():
        if re.search(r"(?<!\w)" + re.escape(alias) + r"(?!\w)", low) and canonical not in found:
            found.append(canonical)

    sections = {
        "education": "education" in low,
        "experience": "experience" in low or "internship" in low,
        "projects": "projects" in low or "project" in low,
        "certifications": "certification" in low or "certificate" in low,
    }

    # Suggest the most likely domain by counting how many of that domain's
    # skills were found in the resume text.
    domain_scores = {}
    for dkey in DOMAINS:
        dskills = {s.lower() for s in domain_skills(dkey)}
        domain_scores[dkey] = sum(1 for f in found if f.lower() in dskills)
    suggested_domain = max(domain_scores, key=domain_scores.get) if any(domain_scores.values()) else None

    return jsonify({
        "filename": file.filename,
        "skills": sorted(found),
        "sections": sections,
        "text_length": len(text),
        "suggested_domain": suggested_domain,
    })


@app.post("/api/chat")
def chat():
    data = request.get_json(force=True)
    message = str(data.get("message", "")).strip()
    profile = data.get("profile", {})
    domain_key = profile.get("domain")
    skills = normalize_skills(profile.get("skills", []))

    top = None
    if profile and domain_key in MODELS:
        predictions = career_predictions(domain_key, profile)
        top = predictions[0]["career"] if predictions else None

    lower = message.lower()
    if "what should i learn" in lower or "next" in lower:
        if top:
            g = skill_gap(domain_key, top, skills)
            if g["missing"]:
                answer = f"Based on your profile, your current top career match is {top}. Focus next on: {', '.join(g['missing'][:4])}."
            else:
                answer = f"Your current skills cover the main requirements for {top}. Build projects and prepare your resume/interviews."
        else:
            answer = "Select a domain and complete your career assessment first so I can give personalized guidance."
    elif "resume" in lower:
        answer = "Upload your PDF resume in Resume Analyzer. Career Nova AI will extract skills across all domains and suggest a matching domain."
    elif "domain" in lower:
        answer = "Career Nova AI supports IT, Medical, Law, Finance, Government, Design, Education, Engineering, Agriculture, Psychology, Media and Aviation. Pick one to start your assessment."
    elif "career" in lower or "job" in lower:
        answer = f"Your current top match is {top} in the {DOMAINS[domain_key]['label']} domain." if top else "Complete the career assessment to get personalized career guidance."
    else:
        answer = "I can help with career paths, missing skills, roadmaps, resumes, courses and job roles across 12 domains. Ask me what to learn next."

    return jsonify({"answer": answer})


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
