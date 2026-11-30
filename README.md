# Fraudulent Job Posting Detection

Final Year Project — Detects fake job postings using Machine Learning and NLP.

## Features

- NLP text preprocessing (cleaning, stopwords removal, lemmatization)
- TF-IDF vectorization
- 4 ML models compared: Logistic Regression, SVM, Random Forest, Naive Bayes
- Automatic best-model selection by F1 score
- Web UI with image (OCR) and PDF upload support

## Project Structure
## Project Structure

```
Fraudulent-job-detection/
├── app/            # Web application (UI, image/PDF upload, OCR)
├── data/raw/       # Raw job postings dataset
├── models/         # Trained models and TF-IDF vectorizer
├── notebooks/      # Exploration, preprocessing and model experiments
├── src/            # Core code: text preprocessing, training, prediction
├── requirements.txt
└── README.md
```
## How It Works

1. Job posting text is cleaned (stopword removal, lemmatization).
2. Text is converted to features using TF-IDF.
3. Four models are trained and compared: Logistic Regression, SVM, Random Forest and Naive Bayes.
4. The best model, chosen by F1 score, classifies a posting as genuine or fraudulent.
5. Users can paste text or upload an image (OCR) or PDF in the web app.

## Setup

```bash
git clone https://github.com/SubikshaV29-subi/Fraudulent-job-detection.git
cd Fraudulent-job-detection
pip install -r requirements.txt
```

## Run the App

```bash
python app/<your_main_file>.py
```

Then open the local address shown in the terminal.
