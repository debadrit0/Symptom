import pandas as pd
import pickle

print("Analyzing dataset for automatic priority assignment...")

df = pd.read_csv("dataset.csv")

df.fillna("", inplace=True)

emergency_symptoms = [
    "chest pain",
    "unconsciousness",
    "paralysis",
    "seizure",
    "seizures",
    "coma",
    "collapse",
    "slurred speech",
    "facial droop",
    "vision loss",
    "rapid heartbeat",
    "low oxygen",
    "fainting",
    "severe breathlessness",
    "severe bleeding"
]

moderate_symptoms = [
    "high fever",
    "shortness of breath",
    "persistent vomiting",
    "blood in urine",
    "blood in sputum",
    "weight loss",
    "night sweats",
    "dehydration"
]

mild_symptoms = [
    "itching",
    "sneezing",
    "runny nose",
    "mild fever",
    "rash",
    "headache",
    "bloating",
    "indigestion",
    "fatigue"
]

def compute_priority(symptom_text):
    text = symptom_text.lower()

    e_count = sum(1 for s in emergency_symptoms if s in text)
    m_count = sum(1 for s in moderate_symptoms if s in text)
    mild_count = sum(1 for s in mild_symptoms if s in text)

    score = e_count * 4 + m_count * 2 + mild_count

    if score >= 12:
        return 10
    elif score >= 8:
        return 8
    elif score >= 5:
        return 6
    elif score >= 3:
        return 4
    else:
        return 2

priority_dict = {}

print("Computing priority for each disease...\n")

for disease in df["Disease"].unique():
    rows = df[df["Disease"] == disease]

    max_p = 2

    for _, row in rows.iterrows():
        p = compute_priority(row["Symptoms"])
        if p > max_p:
            max_p = p

    priority_dict[disease] = max_p

print("Final automatically generated priorities:")
for k, v in priority_dict.items():
    print(k, "→", v)

pickle.dump(priority_dict, open("disease_priority.pkl", "wb"))

print("\nPriority file saved successfully!")
