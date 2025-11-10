from flask import Blueprint, request, jsonify

diet_bp = Blueprint("diet", __name__)

@diet_bp.route("/suggest", methods=["POST"])
def suggest_diet():
    data = request.get_json()

    if not data:
        return jsonify({"error": "No input data provided"}), 400

    age = data.get("age")
    gender = data.get("gender")
    goal = data.get("goal")
    activity = data.get("activity_level")

    if not all([age, gender, goal, activity]):
        return jsonify({"error": "Missing required fields"}), 400

    # Basic logic for diet recommendation
    if goal.lower() == "weight loss":
        plan = {
            "Breakfast": "Oats with fruits and nuts, green tea",
            "Lunch": "Grilled chicken or paneer with veggies",
            "Snack": "1 apple or handful of almonds",
            "Dinner": "Light soup and salad",
            "Tip": "Avoid sugar and fried food. Drink 3-4 liters of water daily."
        }
    elif goal.lower() == "muscle gain":
        plan = {
            "Breakfast": "Eggs or tofu, peanut butter toast, banana smoothie",
            "Lunch": "Brown rice, dal or chicken, boiled eggs",
            "Snack": "Protein shake or Greek yogurt",
            "Dinner": "Oats, boiled veggies, milk",
            "Tip": "Add strength training and eat every 3-4 hours."
        }
    else:  # maintain or default
        plan = {
            "Breakfast": "Whole wheat toast, eggs, or fruits",
            "Lunch": "Balanced carbs + protein + veggies",
            "Snack": "Nuts or fruit",
            "Dinner": "Light meal with soup/salad",
            "Tip": "Stay consistent and sleep well."
        }

    return jsonify({
        "message": "Personalized Diet Plan",
        "age": age,
        "gender": gender,
        "goal": goal,
        "activity_level": activity,
        "diet_plan": plan
    }), 200
