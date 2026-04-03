import streamlit as st
import hashlib
import os
import json

# Persistence
USERS_FILE = "data/users.json"

def ensure_data_dir():
    if not os.path.exists("data"):
        os.makedirs("data")
    if not os.path.exists(USERS_FILE):
        with open(USERS_FILE, "w") as f:
            json.dump({}, f)

def load_users():
    ensure_data_dir()
    with open(USERS_FILE, "r") as f:
        return json.load(f)

def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f)

def hash_password(pw):
    return hashlib.sha256(pw.encode()).hexdigest()

def login_signup():
    if "auth_mode" not in st.session_state:
        st.session_state.auth_mode = "Sign In"

    st.markdown("""
    <style>
    /* Reset & Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');
    
    [data-testid="stHeader"], [data-testid="stSidebar"], [data-testid="stToolbar"], footer { display: none !important; }
    
    /* Bulletproof 50/50 Split Background */
    .stApp { 
        background-color: #ffffff !important; 
        background-image: linear-gradient(180deg, #7c3aed 0%, #3b82f6 100%) !important;
        background-size: 50vw 100vh !important;
        background-position: left top !important;
        background-attachment: fixed !important;
        background-repeat: no-repeat !important;
        font-family: 'Inter', sans-serif !important; 
    }
    [data-testid="stAppViewContainer"], .stApp > header { background: transparent !important; }
    
    /* Layout Overrides */
    .block-container { max-width: 100vw !important; padding: 0 !important; }
    
    /* Root 50/50 Columns container */
    div.block-container > div > div > div > div[data-testid="stVerticalBlock"] > div[data-testid="stHorizontalBlock"]:first-of-type {
        align-items: stretch !important; height: 100vh !important; gap: 0 !important;
    }

    /* Left Branding Wrapper */
    .branding-wrap { padding: 4vw !important; color: white !important; display: flex; flex-direction: column; justify-content: center; height: 100vh; position: relative; }
    .hero-title { font-size: 3.8rem; font-weight: 800; line-height: 1.25; margin-bottom: 2.5rem; color: white !important; letter-spacing: -0.02em; }
    .hero-sub { font-size: 1.05rem; opacity: 0.9; line-height: 1.5; max-width: 440px; margin-bottom: 3.5rem; color: white !important; }
    
    .feature-pill { 
        background: rgba(255,255,255,0.06); 
        border: 1px solid rgba(255,255,255,0.1); 
        border-radius: 12px; 
        padding: 14px 18px; 
        margin-bottom: 14px; 
        display: flex; 
        align-items: center; 
        gap: 16px; 
        color: white; 
        max-width: 500px;
    }
    .pill-icon-box { 
        width: 36px; height: 36px; 
        background: rgba(255,255,255,0.15); 
        border-radius: 8px; 
        display: flex; align-items: center; justify-content: center; 
        flex-shrink: 0;
    }

    /* Input Field Styling Framework */
    div[data-testid="stTextInput"] [data-baseweb="input"] {
        background: #ffffff !important;
        border: 1px solid #e2e8f0 !important;
        border-radius: 6px !important;
        transition: all 0.2s ease !important;
        box-shadow: none !important;
        overflow: hidden !important;
    }
    div[data-testid="stTextInput"] [data-baseweb="input"]:focus-within {
        border-color: #5a67d8 !important;
    }
    div[data-testid="stTextInput"] [data-baseweb="base-input"] {
        background: transparent !important;
        border: none !important;
        box-shadow: none !important;
    }
    div[data-testid="stTextInput"] input {
        height: 44px !important;
        font-size: 0.95rem !important;
        color: #111827 !important;
        padding: 0 16px !important;
        background: transparent !important;
        border: none !important;
        box-shadow: none !important;
    }
    div[data-testid="stTextInput"] input::placeholder {
        color: #94a3b8 !important;
    }
    div[data-testid="stTextInput"] input:focus {
        outline: none !important;
        box-shadow: none !important;
    }

    /* All Buttons Global Framework */
    div[data-testid="stButton"] button {
        height: 48px !important; 
        border-radius: 6px !important;
        font-weight: 500 !important;
        font-size: 1rem !important;
        transition: all 0.2s ease !important;
        width: 100% !important;
    }
    
    /* Primary Buttons (Active Toggle & Sign In Submit) */
    div[data-testid="stButton"] button[kind="primary"] {
        background: #5a67d8 !important; 
        border: none !important;
        color: white !important;
        box-shadow: none !important; 
    }
    div[data-testid="stButton"] button[kind="primary"]:hover {
        background: #4c51bf !important;
    }
    
    /* Secondary Buttons (Inactive Toggle) */
    div[data-testid="stButton"] button[kind="secondary"] {
        background: #ffffff !important;
        border: 1px solid #cbd5e1 !important;
        color: #334155 !important;
    }
    div[data-testid="stButton"] button[kind="secondary"]:hover {
        background: #f8fafc !important;
    }
    
    p { margin-bottom: 0 !important; }
    </style>
    """, unsafe_allow_html=True)

    c_left, c_right = st.columns(2)
    
    with c_left:
        st.markdown('''
<div class="branding-wrap">
<div style="display:flex; align-items:center; gap:12px; margin-bottom:4rem;">
<div style="width:40px; height:40px; background:rgba(255,255,255,0.15); border:1px solid rgba(255,255,255,0.2); border-radius:10px; display:flex; align-items:center; justify-content:center; color:white;">
<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m12 3-1.912 5.813a2 2 0 0 1-1.275 1.275L3 12l5.813 1.912a2 2 0 0 1 1.275 1.275L12 21l1.912-5.813a2 2 0 0 1 1.275-1.275L21 12l-5.813-1.912a2 2 0 0 1-1.275-1.275L12 3Z"/></svg>
</div>
<div>
<div style="font-weight:800; font-size:1.3rem; color:white; letter-spacing:-0.02em;">AI Study Partner</div>
<div style="font-size:0.75rem; opacity:0.8; color:white;">Smart Learning Platform</div>
</div>
</div>

<div class="hero-title">Transform Your<br>Learning Journey</div>
<p class="hero-sub">Join thousands of students who are achieving their academic goals with AI-powered study assistance.</p>

<div class="feature-pill">
<div class="pill-icon-box"><svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 5a3 3 0 1 0-5.997.125 4 4 0 0 0-2.526 5.77 4 4 0 0 0 .556 6.588A4 4 0 1 0 12 18Z"/><path d="M12 5a3 3 0 1 1 5.997.125 4 4 0 0 1 2.526 5.77 4 4 0 0 1-.556 6.588A4 4 0 1 1 12 18Z"/><path d="M15 13a4.5 4.5 0 0 1-3-4 4.5 4.5 0 0 1-3 4"/><path d="M17.599 6.5A3 3 0 0 0 13.6 4.6"/><path d="M6.401 6.5A3 3 0 0 1 10.4 4.6"/></svg></div>
<div><div style="font-weight:600; font-size:0.95rem; color:white; margin-bottom:2px;">AI-Powered Learning</div><div style="font-size:0.75rem; opacity:0.7; color:white;">Get personalized study recommendations</div></div>
</div>

<div class="feature-pill">
<div class="pill-icon-box"><svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></svg></div>
<div><div style="font-weight:600; font-size:0.95rem; color:white; margin-bottom:2px;">Smart Goal Tracking</div><div style="font-size:0.75rem; opacity:0.7; color:white;">Track progress and stay motivated</div></div>
</div>

<div class="feature-pill">
<div class="pill-icon-box"><svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg></div>
<div><div style="font-weight:600; font-size:0.95rem; color:white; margin-bottom:2px;">Study Resources</div><div style="font-size:0.75rem; opacity:0.7; color:white;">Access curated learning materials</div></div>
</div>

<div style="position: absolute; bottom: 30px; left: 0; right: 0; text-align: center; font-size: 0.75rem; color: rgba(255,255,255,0.7);">
By continuing, you agree to our <a href="#" style="color: rgba(255,255,255,0.9); text-decoration: underline;">Terms of Service</a> and <a href="#" style="color: rgba(255,255,255,0.9); text-decoration: underline;">Privacy Policy</a>
</div>
</div>
        ''', unsafe_allow_html=True)

    with c_right:
        st.markdown("<div style='height: 12vh;'></div>", unsafe_allow_html=True) 
        _, inner_col, _ = st.columns([1.5, 6, 1.5])
        
        with inner_col:
            mode = st.session_state.auth_mode
            w_title = "Welcome Back!" if mode == "Sign In" else "Create Account"
            w_sub = "Sign in to continue your learning journey" if mode == "Sign In" else "Sign up to start your journey"
            
            # Combine Title and Subtitle into ONE markdown block to avoid Streamlit's native gap stretching
            st.markdown(f"""
                <div style="text-align: center; margin-bottom: 2rem;">
                    <div style="font-size: 1.8rem; font-weight: 800; color: #1e293b; margin-bottom: 0.4rem; letter-spacing: -0.01em; line-height: 1.2;">
                        {w_title}
                    </div>
                    <p style="color: #94a3b8; font-size: 0.95rem; margin-bottom: 0;">
                        {w_sub}
                    </p>
                </div>
            """, unsafe_allow_html=True)
            
            # Simple, beautifully gapped toggle buttons matching the reference image.
            tc1, tc2 = st.columns(2)
            with tc1:
                if st.button("Sign In", key="toggle_signin", use_container_width=True, type="primary" if mode == "Sign In" else "secondary"):
                    st.session_state.auth_mode = "Sign In"
                    st.rerun()
            with tc2:
                if st.button("Sign Up", key="toggle_signup", use_container_width=True, type="primary" if mode == "Sign Up" else "secondary"):
                    st.session_state.auth_mode = "Sign Up"
                    st.rerun()

            if mode == "Sign In":
                st.markdown("<div style='height: 0.5rem;'></div>", unsafe_allow_html=True)
                st.markdown("<p style='font-weight:700; color:#374151; font-size:0.85rem; margin-bottom: 2px !important;'>Email</p>", unsafe_allow_html=True)
                email = st.text_input("email", key="login_email", placeholder="you@university.edu", label_visibility="collapsed")

                st.markdown("<div style='height: 0.5rem;'></div>", unsafe_allow_html=True)
                st.markdown("<p style='font-weight:700; color:#374151; font-size:0.85rem; margin-bottom: 2px !important;'>Password</p>", unsafe_allow_html=True)
                password = st.text_input("password", key="login_password", type="password", placeholder="••••••••", label_visibility="collapsed")

                st.markdown("<div style='text-align:right; margin-bottom:2rem; margin-top:0.3rem;'><a href='#' style='color:#818cf8; font-weight:500; font-size:0.85rem; text-decoration:none;'>Forgot password?</a></div>", unsafe_allow_html=True)

                if st.button("Sign In", key="submit_login", type="primary", use_container_width=True):
                    if email and password:
                        users = load_users()
                        if email in users:
                            user_data = users[email]
                            stored_pw = user_data["password"] if isinstance(user_data, dict) else user_data
                            if stored_pw == hash_password(password) or stored_pw == password:
                                st.session_state.user = email
                                st.session_state.user_name = user_data.get("name", email) if isinstance(user_data, dict) else email
                                st.rerun()
                            else: st.error("Incorrect password")
                        else: st.error("User not found")

            else:
                st.markdown("""
                    <div style="margin-top: 0.5rem;">
                        <p style="font-weight:700; color:#374151; font-size:0.85rem; margin-bottom: 4px;">Name</p>
                    </div>
                """, unsafe_allow_html=True)
                name = st.text_input("name", key="reg_name", placeholder="Alex Student", label_visibility="collapsed")

                st.markdown("""
                    <div style="margin-top: 1.25rem;">
                        <p style="font-weight:700; color:#374151; font-size:0.85rem; margin-bottom: 4px;">Email</p>
                    </div>
                """, unsafe_allow_html=True)
                email = st.text_input("email", key="reg_email", placeholder="you@university.edu", label_visibility="collapsed")

                st.markdown("""
                    <div style="margin-top: 1.25rem;">
                        <p style="font-weight:700; color:#374151; font-size:0.85rem; margin-bottom: 4px;">Password</p>
                    </div>
                """, unsafe_allow_html=True)
                password = st.text_input("password", key="reg_password", type="password", placeholder="••••••••", label_visibility="collapsed")

                st.markdown("<div style='height: 2rem;'></div>", unsafe_allow_html=True)
                
                if st.button("Sign Up", key="submit_signup", type="primary", use_container_width=True):
                    if name and email and password:
                        users = load_users()
                        if email not in users:
                            users[email] = {"name": name, "password": hash_password(password)}
                            save_users(users)
                            st.session_state.user = email
                            st.session_state.user_name = name
                            st.rerun()
                        else: st.error("Account already exists")
                    else: st.warning("Please fill in all fields.")

            # Bottom section replica
            action_text = "Create an account" if mode == "Sign In" else "Sign in"
            question_text = "New here?" if mode == "Sign In" else "Already have an account?"
            
            st.markdown(f"""
                <div style='text-align:center; margin-top:2rem; color:#64748b; font-size:0.95rem;'>
                    {question_text} <span style='color:#5a67d8; font-weight:600; cursor:pointer;'>{action_text}</span>
                </div>
            """, unsafe_allow_html=True)

if __name__ == "__main__":
    login_signup()