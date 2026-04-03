import streamlit as st
from auth import login_signup
from app_pages.dashboard import show_dashboard
from app_pages.smart_notes import show_smart_notes
from app_pages.daily_tasks import show_daily_tasks
from app_pages.focus_timer import show_focus_timer
from app_pages.progress_tracker import show_progress_tracker
from app_pages.study_resources import show_study_resources
from app_pages.planner import show_planner
from app_pages.chatbot import show_chatbot
from app_pages.settings import show_settings
from utils.core import load_css

# Set page config
st.set_page_config(
    page_title="AI Study Partner",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load custom CSS
load_css()

# Initialize session state
if "user" not in st.session_state:
    st.session_state.user = None
if "current_page" not in st.session_state:
    st.session_state.current_page = "Dashboard"

if st.session_state.user is None:
    login_signup()
else:
    # ── Sidebar Content ───────────────────────────────────────────
    with st.sidebar:
        # ── Logo Section ──────────
        st.markdown("""
            <div style='display: flex; align-items: center; gap: 12px; margin-bottom: 2.5rem; padding: 0.5rem;'>
                <div style='background: linear-gradient(135deg, #7c3aed 0%, #3b82f6 100%); width: 44px; height: 44px; border-radius: 14px; display: flex; align-items: center; justify-content: center; color: white; flex-shrink: 0; box-shadow: 0 4px 10px rgba(124, 58, 237, 0.25);'>
                    <svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-sparkles"><path d="M9.937 15.5A2 2 0 0 0 8.5 14.063l-6.135-1.582a.5.5 0 0 1 0-.962L8.5 9.936A2 2 0 0 0 9.937 8.5l1.582-6.135a.5.5 0 0 1 .963 0L14.063 8.5A2 2 0 0 0 15.5 9.937l6.135 1.581a.5.5 0 0 1 0 .964L15.5 14.063a2 2 0 0 0-1.437 1.437l-1.582 6.135a.5.5 0 0 1-.963 0z"/><path d="M20 3v4"/><path d="M22 5h-4"/><path d="M4 17v2"/><path d="M5 18H3"/></svg>
                </div>
                <div>
                    <div style='font-size: 1.15rem; font-weight: 800; color: #0f172a; line-height: 1.2; letter-spacing: -0.01em;'>Study Partner</div>
                    <div style='font-size: 0.65rem; font-weight: 700; color: #6366f1; letter-spacing: 0.05em; margin-top: 1px;'>AI INTELLIGENCE</div>
                </div>
            </div>
        """, unsafe_allow_html=True)

        # ── Navigation List ───────
        pages = [
            "Dashboard",
            "AI Study Planner",
            "Smart Notes",
            "Daily Tasks",
            "Focus Timer",
            "Progress Tracker",
            "Study Resources",
            "Chat with AI",
            "Settings"
        ]

        for page_name in pages:
            is_active = st.session_state.current_page == page_name
            if st.sidebar.button(page_name, key=f"nav_{page_name}", 
                         use_container_width=True, 
                         type="primary" if is_active else "secondary"):
                st.session_state.current_page = page_name
                st.rerun()

        # Spacer
        st.sidebar.markdown("<div style='height: 30px;'></div>", unsafe_allow_html=True)
        
        # ── Bottom Section ────────
        st.sidebar.markdown("<hr style='margin: 1.5rem 0; border: 0; border-top: 1px solid #f1f5f9;'>", unsafe_allow_html=True)
        
        # Productivity Score Widget
        st.sidebar.markdown("""
            <div class='card' style='background: #f8fafc; border: 1px solid #e2e8f0; padding: 1rem; border-radius: 16px; margin-bottom: 1rem;'>
                <div style='display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;'>
                    <div style='font-size: 0.8rem; font-weight: 700; color: #1e293b; display: flex; align-items: center; gap: 6px;'>
                        Productivity
                    </div>
                </div>
                <div style='display: flex; align-items: center; gap: 15px;'>
                    <div style='font-size: 1.25rem; font-weight: 800; color: #0f172a;'>82%</div>
                    <div style='flex-grow: 1; height: 35px; display: flex; align-items: center;'>
                        <svg width="60" height="35" viewBox="0 0 60 35">
                            <path d="M5 30 Q 15 5, 30 15 T 55 10" fill="none" stroke="#6366f1" stroke-width="3" stroke-linecap="round"/>
                        </svg>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)

    # ── Top Bar / Page Routing ─────────────────────────────────────
    page = st.session_state.current_page
    
    # Persistent Top Right Logout (Hide on Chat view because of full-bleed custom header)
    if page != "Chat with AI":
        tcol1, tcol2 = st.columns([12, 1.2])
        with tcol2:
            st.markdown('<div class="logout-btn-wrapper">', unsafe_allow_html=True)
            if st.button("Logout", key="top_logout", use_container_width=True, type="secondary"):
                st.session_state.user = None
                st.session_state.current_page = "Dashboard"
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)

    if page == "Dashboard": show_dashboard()
    elif page == "AI Study Planner": show_planner()
    elif page == "Smart Notes": show_smart_notes()
    elif page == "Daily Tasks": show_daily_tasks()
    elif page == "Focus Timer": show_focus_timer()
    elif page == "Progress Tracker": show_progress_tracker()
    elif page == "Study Resources": show_study_resources()
    elif page == "Chat with AI": show_chatbot()
    elif page == "Settings": show_settings()