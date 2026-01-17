def generate_recommendations(student):
    recs = []

    if student["attendance"] < 75:
        recs.append("Attend classes regularly to improve understanding.")

    if student["study_hours"] < 10:
        recs.append("Increase weekly study hours with a fixed schedule.")

    if student["assignment_completion"] == 0:
        recs.append("Complete assignments on time.")

    if student["predicted_performance"] == "At Risk":
        recs.append("Seek mentoring and revise weak subjects.")

    if not recs:
        recs.append("Excellent performance. Keep it up!")

    return recs


def get_recommendations(attendance, study_hours, assignment_completion):
    tips = []

    if attendance < 75:
        tips.append("📌 Improve class attendance for better understanding.")

    if study_hours < 12:
        tips.append("📌 Increase weekly study hours to strengthen concepts.")

    if assignment_completion == 0:
        tips.append("📌 Complete assignments consistently to improve performance.")

    if not tips:
        tips.append("🎉 Keep up the great work!")

    return tips
