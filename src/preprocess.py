import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Download NLTK data (only runs first time)
for pkg in ["stopwords", "wordnet", "omw-1.4"]:
    try:
        nltk.data.find(f"corpora/{pkg}")
    except LookupError:
        nltk.download(pkg, quiet=True)


def clean_text(text):
    """Apply full NLP cleaning pipeline to a single text string."""
    if not isinstance(text, str):
        return ""

    # 1. Lowercase
    text = text.lower()

    # 2. Remove URLs
    text = re.sub(r"http\S+|www\S+", "", text)

    # 3. Remove emails
    text = re.sub(r"\S+@\S+", "", text)

    # 4. Remove anything that isn't a letter or space
    text = re.sub(r"[^a-zA-Z\s]", "", text)

    # 5. Tokenize + remove stopwords + lemmatize
    stop_words = set(stopwords.words("english"))
    lemmatizer = WordNetLemmatizer()
    tokens = [
        lemmatizer.lemmatize(w)
        for w in text.split()
        if w not in stop_words and len(w) > 2
    ]

    return " ".join(tokens)


def combine_features(df):
    """Combine multiple text columns into one cleaned column."""
    text_cols = ["title", "company_profile", "description",
                 "requirements", "benefits"]
    cols = [c for c in text_cols if c in df.columns]

    df["combined_text"] = df[cols].fillna("").agg(" ".join, axis=1)
    df["cleaned_text"] = df["combined_text"].apply(clean_text)

    return df