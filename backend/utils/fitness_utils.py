def fitness_suggestion(height, weight):
    try:
        height_m = height / 100  # convert cm to meters
        bmi = weight / (height_m ** 2)
    except ZeroDivisionError:
        return "Invalid height."

    if bmi < 18.5:
        category = "Underweight"
        advice = "Increase calorie intake with protein-rich foods and regular strength training."
    elif 18.5 <= bmi < 24.9:
        category = "Normal weight"
        advice = "Maintain a balanced diet and continue regular exercise."
    elif 25 <= bmi < 29.9:
        category = "Overweight"
        advice = "Focus on cardio, reduce sugar intake, and eat more vegetables."
    else:
        category = "Obese"
        advice = "Consult a dietitian, do low-impact cardio, and maintain a calorie deficit."

    return f"BMI: {bmi:.2f} ({category}). {advice}"
