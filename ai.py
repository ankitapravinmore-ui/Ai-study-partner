import streamlit as st


def show_ai_assistant():

    st.title("🤖 AI Study Assistant")streamlit --version

    question = st.text_input("Ask your study question")

    if question:

        question = question.lower()

        if "exam" in question:
            st.success("Start revision at least 2 weeks before exams")

        elif "focus" in question:
            st.success("Try Pomodoro: 25 mins study + 5 mins break")

        elif "time" in question:
            st.success("Study during your peak productivity hours")

        else:
            st.success("Stay consistent and revise daily")