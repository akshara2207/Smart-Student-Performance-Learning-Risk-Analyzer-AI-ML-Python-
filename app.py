import streamlit as st
from model import predict_student
from recommendation import get_recommendations
import matplotlib.pyplot as plt

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Smart Student Performance Analyzer",
    page_icon="🎓",
    layout="wide"
)

# ---------- CUSTOM CSS ----------
st.markdown("""
<style>
.metric-card {
    background-color: #1f2933;
    padding: 20px;
    border-radius: 12px;
    text-align: center;
}
.good { color: #22c55e; }
.average { color: #facc15; }
.risk { color: #ef4444; }
</style>
""", unsafe_allow_html=True)

# ---------- TITLE ----------
st.markdown("## 🎓 Smart Student Performance Analyzer")
st.caption("AI-powered system to analyze student performance and give recommendations")

st.divider()

# ---------- LAYOUT ----------
left_col, right_col = st.columns([1, 1.2])

# ---------- INPUT PANEL ----------
with left_col :
    st.subheader("📥 Student Inputs")

    attendance = st.slider("Attendance (%)", 0, 100, 80)
    study_hours = st.slider("Study Hours / Week", 0, 30, 16)
    assignment_count = st.number_input(
        "Assignments Completed",
        min_value=0,
        max_value=10,
        value=5
    )

    assignment_completion = 1 if assignment_count >= 5 else 0

    analyze = st.button("🔍 Analyze Student", use_container_width=True)

# ---------- RESULT PANEL ----------
with right_col :
    st.subheader("📊 Analysis Result")

    if analyze:
        performance = predict_student([
            attendance,
            study_hours,
            assignment_completion
        ])

        recommendations = get_recommendations(
            attendance,
            study_hours,
            assignment_completion
        )

        # ----- STATUS CARD -----
        if performance == "Good":
            icon = "✅"
            cls = "good"
        elif performance == "Average":
            icon = "⚠️"
            cls = "average"
        else:
            icon = "❌"
            cls = "risk"

        st.markdown(f"""
        <div class="metric-card">
            <h2 class="{cls}">{icon} {performance}</h2>
            <p>Predicted Student Performance</p>
        </div>
        """, unsafe_allow_html=True)

        st.write("")

        # ----- BAR CHART -----
        fig, ax = plt.subplots()
        metrics = ["Attendance", "Study Hours", "Assignments"]
        values = [attendance, study_hours * 3, assignment_count * 10]

        ax.bar(metrics, values)
        ax.set_title("Student Metrics Overview")

        st.pyplot(fig)

        # ----- RECOMMENDATIONS -----
        st.subheader("📌 Recommendations")
        for rec in recommendations:
            st.markdown(f"- {rec}")
