import pandas as pd
import random

def generate_data():
    data = []

    for _ in range(100):
        attendance = random.randint(50, 100)
        study_hours = random.randint(5, 25)
        assignment = random.choice([0, 1])

        if attendance > 75 and study_hours > 10 and assignment == 1:
            performance = "Good"
        elif attendance > 65 and study_hours < 10 and assignment == 1:
            performance = "Average"
        else:
            performance = "At Risk"

        data.append([
            attendance,
            study_hours,
            assignment,
            performance
        ])

    df = pd.DataFrame(data, columns=[
        "attendance",
        "study_hours",
        "assignment_completion",
        "performance"
    ])

    df.to_csv("student_data.csv", index=False)

if __name__ == "__main__":
    generate_data()
