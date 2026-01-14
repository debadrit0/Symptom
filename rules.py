def check_emergency(symptom_text, predicted_disease=""):

    emergency_symptoms = [
        "chest pain",
        "shortness of breath",
        "breathlessness",
        "paralysis",
        "slurred speech",
        "severe bleeding",
        "loss of consciousness",
        "fainting",
        "uncontrolled vomiting",
        "stiff neck with fever"
    ]

    emergency_diseases = [
        "heart attack",
        "stroke",
        "rabies",
        "tetanus",
        "severe pneumonia",
        "anaphylaxis"
    ]

    text = symptom_text.lower()

    for es in emergency_symptoms:
        if es in text:
            return True, "Symptom Red-Flag Detected"

    if predicted_disease.lower() in emergency_diseases:
        return True, "Predicted Disease is Critical"

    return False, "No Emergency Indicators"
