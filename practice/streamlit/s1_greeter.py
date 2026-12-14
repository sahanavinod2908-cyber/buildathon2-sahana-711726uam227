"""
🟢 EASY · Exercise S1: Greeter
Task: a name box + a language dropdown (English / Tamil / Hindi).
      The button shows a greeting in the chosen language.

1. TYPE the code from 03-PRACTICE.md, Exercise S1, below this box. Typing it (not pasting) is how you learn.
2. Run it (terminal in the practice/streamlit folder):
       streamlit run s1_greeter.py
3. "Your turn": make the change from the guide, so this file shows YOUR work.
4. Push your practice (see the end of 03-PRACTICE.md).
"""
# Type the code from the guide here (start with: import streamlit as st).
import streamlit as st

st.title("Greeter")

name = st.text_input("Enter your name")
language = st.selectbox("Choose a language", ["English", "Tamil", "Hindi"])
time_of_day = st.selectbox("Time of day", ["Morning", "Afternoon", "Evening"])

greetings = {
    "English": {
        "Morning": "Good morning",
        "Afternoon": "Good afternoon",
        "Evening": "Good evening",
    },
    "Tamil": {
        "Morning": "காலை வணக்கம்",
        "Afternoon": "மதிய வணக்கம்",
        "Evening": "மாலை வணக்கம்",
    },
    "Hindi": {
        "Morning": "सुप्रभात",
        "Afternoon": "नमस्ते",
        "Evening": "शुभ संध्या",
    },
}

if st.button("Greet"):
    clean_name = name.strip() if name.strip() else "friend"
    phrase = greetings[language][time_of_day]
    st.success(f"{phrase}, {clean_name}!")