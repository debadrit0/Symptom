import pickle
import pandas as pd

print("Loading model and vectorizer...")

model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

print("Loading dataset and priorities...")

disease_priority = pickle.load(open("disease_priority.pkl", "rb"))

df = pd.read_csv("dataset.csv")
df.fillna("", inplace=True)

def predict(symptom_input):

    symptom_input = symptom_input.strip()

    # ---- BYPASS IF USER TYPED DISEASE NAME DIRECTLY ----

    for disease in df["Disease"].unique():
        if disease.lower() == symptom_input.lower():
            print("Exact disease name entered. Bypassing ML.")
            return [{
                "disease": disease,
                "priority": disease_priority.get(disease, 10),
                "score": 10.0
            }]

    # ---- OTHERWISE USE SYMPTOM BASED PREDICTION ----

    symptoms = symptom_input.lower()

    X_test = vectorizer.transform([symptoms])

    probs = model.predict_proba(X_test)[0]

    classes = model.classes_

    results = []

    for i in range(len(classes)):
        weight = disease_priority.get(classes[i], 2)
        final_score = float(probs[i]) * weight

        results.append({
            "disease": classes[i],
            "priority": weight,
            "score": round(final_score, 3)
        })

    results.sort(key=lambda x: x["score"], reverse=True)

    return results[:3]
