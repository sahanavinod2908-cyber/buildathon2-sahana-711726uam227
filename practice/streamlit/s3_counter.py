"""
🔴 HARD · Exercise S3: Counter with reset
Task: two buttons, +1 and Reset. The count must NOT reset by itself when you click.

1. Copy the code from 03-PRACTICE.md, Exercise S3, below this box, and read "How it works".
2. Run it (terminal in the practice/streamlit folder):
       streamlit run s3_counter.py
3. "Your turn": add the -1 button from the guide, so this file shows YOUR work.
4. Push your practice (see the end of 03-PRACTICE.md).
"""
# Put the code from the guide here (start with: import streamlit as st).
import streamlit as st

st.title("Counter")

if "count" not in st.session_state:
    st.session_state.count = 0

step = st.selectbox("Step size", [1, 5, 10], index=0)
goal = st.number_input("Target goal", min_value=1, value=10, step=1)

col1, col2, col3 = st.columns(3)
with col1:
    if st.button(f"➖ -{step}"):
        st.session_state.count = max(0, st.session_state.count - step)
with col2:
    if st.button(f"➕ +{step}"):
        st.session_state.count += step
with col3:
    if st.button("🔄 Reset"):
        st.session_state.count = 0

st.metric("Current Count", f"{st.session_state.count} / {goal}")
st.progress(min(st.session_state.count / goal, 1.0))

if st.session_state.count >= goal:
    st.success("Target reached!")