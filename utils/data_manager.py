import streamlit as st
import datetime
import json
import os

DATA_FILE = "data/user_data.json"

def load_user_data(username):
    data = {}
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            try:
                data = json.load(f)
            except:
                data = {}
    
    defaults = {
        "subjects": [],
        "exam_date": str(datetime.date.today() + datetime.timedelta(days=30)),
        "tasks": [],
        "marks": {},
        "study_hours": {}
    }
    
    user_dict = data.get(username, {})
    if not isinstance(user_dict, dict):
        user_dict = {}
        
    # Merge defaults for missing or null keys
    for key, value in defaults.items():
        if user_dict.get(key) is None:
            user_dict[key] = value
            
    return user_dict

def save_user_data(username, data):
    if not os.path.exists("data"):
        os.makedirs("data")
    all_data = {}
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            try:
                all_data = json.load(f)
            except json.JSONDecodeError:
                all_data = {}
    all_data[username] = data
    with open(DATA_FILE, "w") as f:
        json.dump(all_data, f, indent=4)
