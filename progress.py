import streamlit as st


def show_progress():

    st.title("📈 Progress Tracker")

    try:

        with open("data/progress.txt", "r") as file:
            data = file.readlines()

        if len(data) == 0:
            st.warning("No study plans yet")

        else:

            for item in data:
                st.write("✔", item)

    except:

        st.warning("Progress file missing")