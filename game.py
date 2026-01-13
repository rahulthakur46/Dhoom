import streamlit as st
import random

st.title("🎯 Number Guessing Game")

if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.over = False

st.write("Guess a number between 1 and 100")

guess = st.number_input(
    "Enter your number",
    min_value=1,
    max_value=100,
    step=1
)

if st.button("Check"):
    st.session_state.attempts += 1

    if guess < st.session_state.number:
        st.warning("Too Low 🔽")
    elif guess > st.session_state.number:
        st.warning("Too High 🔼")
    else:
        st.balloons()   # 🎉 FATKE 🎉
        st.success("🎉 Golu Won!")
        st.info(f"Attempts: {st.session_state.attempts}")
        st.session_state.over = True

if st.session_state.over:
    if st.button("Play Again 🔄"):
        st.session_state.number = random.randint(1, 100)
        st.session_state.attempts = 0
        st.session_state.over = False