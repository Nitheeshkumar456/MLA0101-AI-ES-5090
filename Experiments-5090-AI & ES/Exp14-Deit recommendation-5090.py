def recommend(age, bmi, condition):
    if bmi > 25:
        return "Low-carb diet"
    elif bmi < 18.5:
        return "High-protein diet"
    elif condition.lower() == "diabetes":
        return "Sugar-free diet"
    else:
        return "Balanced diet"

age = 25
bmi = 27
condition = "None"

print("Recommended Diet:", recommend(age, bmi, condition))
