from pathlib import Path
import pandas as pd
import joblib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score, classification_report, ConfusionMatrixDisplay

BASE = Path(__file__).resolve().parent


def train():
    data = pd.read_csv(BASE / 'datasets' / 'documents.csv')
    x_train, x_test, y_train, y_test = train_test_split(
        data['text'], data['category'], test_size=0.25, random_state=42,
        stratify=data['category'])
    model = make_pipeline(TfidfVectorizer(stop_words='english'), MultinomialNB())
    model.fit(x_train, y_train)
    predicted = model.predict(x_test)
    report = f'Accuracy: {accuracy_score(y_test, predicted):.2%}\n' + classification_report(y_test, predicted, zero_division=0)
    print(report)
    (BASE / 'models').mkdir(exist_ok=True)
    (BASE / 'models' / 'evaluation.txt').write_text(report)
    ConfusionMatrixDisplay.from_predictions(y_test, predicted, xticks_rotation=20)
    plt.tight_layout()
    plt.savefig(BASE / 'models' / 'confusion_matrix.png')
    plt.close()
    joblib.dump(model, BASE / 'models' / 'classifier.joblib')


if __name__ == '__main__':
    train()
