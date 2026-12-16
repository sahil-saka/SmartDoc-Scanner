from pathlib import Path
from functools import lru_cache
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer

BASE = Path(__file__).resolve().parent


@lru_cache(maxsize=1)
def load_classifier():
    return joblib.load(BASE / 'models' / 'classifier.joblib')


def classify_document(text):
    return load_classifier().predict([text])[0]


def extract_keywords(text, count=8):
    vectorizer = TfidfVectorizer(stop_words='english')
    try:
        scores = vectorizer.fit_transform([text]).toarray()[0]
    except ValueError:
        return []
    words = vectorizer.get_feature_names_out()
    indices = scores.argsort()[::-1][:count]
    return [words[index] for index in indices]
