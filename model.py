# model.py
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

class DisinformationClassifier:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(stop_words='english', max_df=0.9, ngram_range=(1, 2))
        self.model = LogisticRegression()
        self.is_trained = False

    def train(self, csv_path: str = "data/sample_posts.csv"):
        """Trains the ML classifier on the dataset."""
        df = pd.read_csv(csv_path)
        X = df['text']
        y = df['label'].map({'fake': 1, 'real': 0})  # 1 = Fake/Disinformation, 0 = Real

        X_tfidf = self.vectorizer.fit_transform(X)
        self.model.fit(X_tfidf, y)
        self.is_trained = True

    def predict(self, text: str) -> dict:
        """Predicts disinformation probability for new text input."""
        if not self.is_trained:
            self.train()

        X_tfidf = self.vectorizer.transform([text])
        proba = self.model.predict_proba(X_tfidf)[0][1]  # Probability of fake class
        ai_score = round(float(proba * 100), 2)

        return {
            "ai_disinfo_probability": ai_score,
            "prediction": "DISINFORMATION" if ai_score >= 50 else "GENUINE / REAL"
        }

if __name__ == "__main__":
    clf = DisinformationClassifier()
    clf.train()
    sample = "Free smartphone giveaway! Share fast to win!"
    print("ML Model Output:", clf.predict(sample))