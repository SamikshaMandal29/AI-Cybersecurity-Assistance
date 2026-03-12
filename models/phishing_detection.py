import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

def train_phishing_model(file_path="data/emails.csv"):
    emails = pd.read_csv(file_path)
    vectorizer = TfidfVectorizer(stop_words="english")
    X = vectorizer.fit_transform(emails['text'])
    y = emails['label']
    model = LogisticRegression()
    model.fit(X, y)
    return model, vectorizer

def predict_email(model, vectorizer, email_text):
    sample_vec = vectorizer.transform([email_text])
    return model.predict(sample_vec)[0]