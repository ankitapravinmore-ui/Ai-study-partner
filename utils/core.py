import streamlit as st
import os

def load_css():
    css_path = os.path.join("assets", "style.css")
    if os.path.exists(css_path):
        with open(css_path, encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    else:
        st.warning("Style CSS not found.")

def get_motivational_quote():
    import random
    quotes = [
        "Believe in yourself and all that you are.",
        "The expert in anything was once a beginner.",
        "Success is consistent progress towards a goal.",
        "Your only limit is your mind.",
        "Don't stop until you're proud.",
        "Education is the most powerful weapon which you can use to change the world.",
        "The secret of getting ahead is getting started."
    ]
    return random.choice(quotes)
