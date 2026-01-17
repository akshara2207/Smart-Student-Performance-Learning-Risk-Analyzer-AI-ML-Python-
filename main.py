from model import predict_student
from analysis import analyze_risk
from recommendation import generate_recommendations

def main():
    # Sample student input
    student = {
        "attendance": 62,
        "study_hours": 8,
        "assignment_completion": 0
    }

    performance = predict_student([
        student["attendance"],
        student["study_hours"],
        student["assignment_completion"]
    ])

    student["predicted_performance"] = performance

    risks = analyze_risk(student)
    recommendations = generate_recommendations(student)

    print("\n--- Student AI Performance Report ---\n")
    print("Attendance:", student["attendance"])
    print("Study Hours:", student["study_hours"])
    print("Assignments Completed:", "Yes" if student["assignment_completion"] else "No")
    print("Predicted Performance:", performance)

    print("\nIdentified Risks:")
    for r in risks:
        print("-", r)

    print("\nAI Recommendations:")
    for i, rec in enumerate(recommendations, 1):
        print(f"{i}. {rec}")

if __name__ == "__main__":
    main()
