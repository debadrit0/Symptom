from flask import Flask, request, jsonify
from predictor import predict
import pandas as pd

app = Flask(__name__)

print("Loading dataset for API...")

df = pd.read_csv("dataset.csv")

df.fillna("", inplace=True)

emergency_diseases = [
    "Heart Attack",
    "Stroke",
    "Sepsis",
    "Meningitis",
    "Anaphylaxis",
    "Acute Asthma",
    "Drug Overdose",
    "Heat Stroke",
    "Retinal Detachment",
    "Acute Respiratory Distress",
    "Appendicitis",
    "Acute Pneumonia",
    "Epilepsy",
    "Glaucoma",
    "Hypothermia",
    "Toxic Shock Syndrome"
]

@app.route("/check", methods=["POST"])
def check():

    data = request.get_json()

    symptoms = data.get("symptoms", "")

    predictions = predict(symptoms)

    primary = predictions[0]["disease"]

    row = df[df["Disease"] == primary].iloc[0]

    disease_type = row["Type"]

    is_emergency = primary in emergency_diseases

    infectious = list(df[df["Type"] == "Infectious"]["Disease"].unique())
    noninfectious = list(df[df["Type"] == "Noninfectious"]["Disease"].unique())

    return jsonify({
        "input_symptoms": symptoms,
        "primary_prediction": primary,
        "type": disease_type,
        "emergency": is_emergency,
        "predicted_diseases": predictions
    })


print("Starting Flask API...")
app.run(debug=True)
