def analyze_risk(student):
    risks = []

    if student["attendance"] < 75:
        risks.append("Low Attendance")

    if student["study_hours"] < 10:
        risks.append("Low Study Hours")

    if student["assignment_completion"] == 0:
        risks.append("Assignments Not Completed")

    return risks
