"""
🟡 MEDIUM · Exercise S2: Marks table
Task: three number inputs (Maths, Physics, Chemistry).
      Show the AVERAGE with st.metric, and a BAR CHART of the marks.

There is NO solution for this one: you write it. The starter code below already runs.
Do the TODOs one at a time, and save + check the browser after each one.

Run it (terminal in the practice/streamlit folder):
    streamlit run s2_marks.py

Stuck? Ask your AI tutor: "I'm on TODO 2 of practice S2. Give me one hint, not the answer."
"""
import streamlit as st

st.title("📊 Marks Table")

col1, col2, col3 = st.columns(3)
maths = col1.number_input("Maths", min_value=0, max_value=100, value=80)
import streamlit as st

st.title("Marks Calculator")

name = st.text_input("Student name")

col1, col2, col3 = st.columns(3)
with col1:
    m1 = st.number_input("Subject 1", min_value=0.0, max_value=100.0, value=0.0, step=1.0)
with col2:
    m2 = st.number_input("Subject 2", min_value=0.0, max_value=100.0, value=0.0, step=1.0)
with col3:
    m3 = st.number_input("Subject 3", min_value=0.0, max_value=100.0, value=0.0, step=1.0)

max_per_subject = st.selectbox("Max marks per subject", [100, 50, 25], index=0)

if st.button("Calculate"):
    student = name.strip() if name.strip() else "Student"
    total = m1 + m2 + m3
    max_total = max_per_subject * 3
    percentage = (total / max_total) * 100 if max_total > 0 else 0

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "Needs Improvement"

    st.subheader(f"Result for {student}")
    st.metric("Total Marks", f"{total:g} / {max_total}")
    st.metric("Percentage", f"{percentage:.2f}%")
    st.success(f"Grade: {grade}")