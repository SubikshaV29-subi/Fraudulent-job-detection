import pickle
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.preprocess import clean_text


def load_models():
    """Load best model and vectorizer."""
    with open("models/best_model.pkl", "rb") as f:
        model = pickle.load(f)
    with open("models/tfidf_vectorizer.pkl", "rb") as f:
        tfidf = pickle.load(f)
    return model, tfidf


def predict(text, model=None, tfidf=None):
    """Predict whether a job posting is fraudulent."""
    if model is None:
        model, tfidf = load_models()

    cleaned = clean_text(text)
    vec = tfidf.transform([cleaned])

    pred = model.predict(vec)[0]
    prob = model.predict_proba(vec)[0]

    return int(pred), float(prob[1])


if __name__ == "__main__":
    # Quick test
    sample = "Work from home, earn $5000 per week, no experience needed, pay registration fee"
    label, conf = predict(sample)
    print(f"Prediction: {'FRAUDULENT' if label == 1 else 'LEGITIMATE'}")
    print(f"Fraud probability: {conf:.4f}")