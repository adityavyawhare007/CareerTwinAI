import joblib
from pathlib import Path
from functools import lru_cache

BASE_DIR = Path(__file__).resolve().parent


@lru_cache(maxsize=1)
def load_ml_model():

    model = joblib.load(
        BASE_DIR / "models" / "career_ml_model.pkl"
    )

    encoder = joblib.load(
        BASE_DIR / "models" / "skill_encoder.pkl"
    )

    return model, encoder


def get_ml_scores(branch, selected_skills):

    try:

        model, encoder = load_ml_model()

        if isinstance(selected_skills, str):
            selected_skills = selected_skills.split(",")

        known = set(encoder.classes_)

        branch_feature = "branch:" + branch.strip().lower()

        if branch_feature not in known:
            return {}

        skill_features = {
            "skill:" + skill.strip().lower()
            for skill in (selected_skills or [])
            if isinstance(skill, str) and skill.strip()
        }

        skill_features = skill_features & known

        if not skill_features:
            return {}

        features = [branch_feature] + sorted(skill_features)

        X = encoder.transform([features])

        probabilities = model.predict_proba(X)[0]

        return {
            career: float(probability * 100)
            for career, probability in zip(
                model.classes_, probabilities
            )
        }

    except Exception as error:

        print("ML Engine unavailable:", error)

        return {}