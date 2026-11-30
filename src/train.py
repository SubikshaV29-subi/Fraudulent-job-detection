import os
import sys
import pickle
import shutil
import pandas as pd

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, f1_score
from src.preprocess import combine_features


def main():
    print("=" * 60)
    print("FAKE JOB POSTING DETECTION - TRAINING PIPELINE")
    print("=" * 60)

    # 1. Load raw dataset
    raw_path = "data/raw/fake_job_postings.csv"
    if not os.path.exists(raw_path):
        print(f"❌ Dataset not found at {raw_path}")
        return

    print(f"\n📖 Loading {raw_path}...")
    df = pd.read_csv(raw_path)
    print(f"   Rows: {len(df)}  |  Columns: {len(df.columns)}")

    # 2. Preprocess (NLP cleaning)
    print("\n🧹 Applying NLP preprocessing...")
    df = combine_features(df)
    print("   ✅ Text cleaned")

    # 3. Save cleaned data
    os.makedirs("data/processed", exist_ok=True)
    df.to_csv("data/processed/cleaned_data.csv", index=False)
    print("   💾 Saved data/processed/cleaned_data.csv")

    # 4. Split features and target
    X = df["cleaned_text"]
    y = df["fraudulent"]
    print(f"\n📊 Class distribution:")
    print(f"   Legitimate (0): {(y == 0).sum()}")
    print(f"   Fraudulent (1): {(y == 1).sum()}")

    # 5. Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"\n✂️  Train size: {len(X_train)} | Test size: {len(X_test)}")

    # 6. TF-IDF vectorization
    print("\n🔢 Applying TF-IDF vectorization...")
    tfidf = TfidfVectorizer(max_features=5000, ngram_range=(1, 2))
    X_train_tfidf = tfidf.fit_transform(X_train)
    X_test_tfidf = tfidf.transform(X_test)
    print(f"   Vocabulary size: {len(tfidf.vocabulary_)}")

    # 7. Save vectorizer
    os.makedirs("models", exist_ok=True)
    with open("models/tfidf_vectorizer.pkl", "wb") as f:
        pickle.dump(tfidf, f)
    print("   ✅ Saved models/tfidf_vectorizer.pkl")

    # 8. Define models
    models = {
        "logistic_regression": LogisticRegression(
            class_weight="balanced", max_iter=1000, random_state=42
        ),
        "svm": SVC(
            class_weight="balanced", kernel="linear",
            probability=True, random_state=42
        ),
        "random_forest": RandomForestClassifier(
            n_estimators=100, class_weight="balanced",
            random_state=42, n_jobs=-1
        ),
        "naive_bayes": MultinomialNB(),
    }

    # 9. Train each model
    results = {}
    print("\n" + "=" * 60)
    print("TRAINING MODELS")
    print("=" * 60)

    for name, model in models.items():
        print(f"\n🔧 Training {name}...")
        model.fit(X_train_tfidf, y_train)
        y_pred = model.predict(X_test_tfidf)

        acc = accuracy_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred)
        results[name] = {"accuracy": acc, "f1": f1}

        print(f"   ✅ Accuracy: {acc:.4f}")
        print(f"   ✅ F1 (fraudulent): {f1:.4f}")

        with open(f"models/{name}.pkl", "wb") as f:
            pickle.dump(model, f)
        print(f"   💾 Saved models/{name}.pkl")

    # 10. Pick best model by F1
    best_name = max(results, key=lambda k: results[k]["f1"])
    print("\n" + "=" * 60)
    print(f"🏆 BEST MODEL: {best_name}")
    print(f"   Accuracy: {results[best_name]['accuracy']:.4f}")
    print(f"   F1 Score: {results[best_name]['f1']:.4f}")
    print("=" * 60)

    shutil.copy(f"models/{best_name}.pkl", "models/best_model.pkl")
    print(f"   💾 Saved models/best_model.pkl (copy of {best_name})")

    # 11. Summary
    print("\n📋 SUMMARY")
    print("-" * 60)
    for name, r in results.items():
        marker = " 🏆" if name == best_name else ""
        print(f"   {name:22s} | Acc: {r['accuracy']:.4f} | F1: {r['f1']:.4f}{marker}")
    print("\n✅ Training complete! Run the app with:")
    print("   streamlit run app/app.py")


if __name__ == "__main__":
    main()