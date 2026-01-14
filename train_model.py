import pandas as pd
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neural_network import MLPClassifier

print("Loading dataset...")
df = pd.read_csv("dataset.csv")

df.fillna("", inplace=True)

print("Preparing training data...")

X = df["Symptoms"].astype(str)
y = df["Disease"]

print("Vectorizing symptoms...")

vectorizer = TfidfVectorizer()

X_vec = vectorizer.fit_transform(X)

print("Training disease prediction model...")

model = MLPClassifier(hidden_layer_sizes=(80, 40), max_iter=700)

model.fit(X_vec, y)

print("Saving trained model...")

pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(vectorizer, open("vectorizer.pkl", "wb"))

print("Model training completed successfully!")
