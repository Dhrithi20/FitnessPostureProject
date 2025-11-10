import random

def analyze_posture(image_path):
    """
    Simulate posture analysis (replace with ML model later)
    """
    feedback_list = [
        "Your posture is good. Maintain this alignment!",
        "Slight slouch detected. Try to keep your back straight.",
        "Neck tilted forward. Adjust your sitting position.",
        "Uneven shoulder height detected. Stretch your shoulders regularly.",
        "Lower back strain detected. Include core exercises in your routine."
    ]
    return random.choice(feedback_list)
