import streamlit as st
from utils.data_manager import load_user_data
from utils.core import get_motivational_quote
import datetime
import pandas as pd

def show_dashboard():
    user = st.session_state.user
    
    # ── Updated Premium Header ──────────────────────────────────────────
    st.markdown(f"""
        <div style='margin-bottom: 2rem;'>
            <h1 style='margin: 0; font-size: 2rem; font-weight: 800; color: #0f172a; display: flex; align-items: center;'>
                Good Afternoon 
                <svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#f59e0b" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="margin: 0 10px;"><circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/></svg>
                {user.split('@')[0].capitalize()}!
            </h1>
            <p style='color: #64748b; margin-top: 4px; font-weight: 500;'>Welcome back! Here's your personalized study overview for today.</p>
        </div>
    """, unsafe_allow_html=True)
    
    # ── Quick Actions ───────────────────────────────────────────────────
    st.write("#### Quick Actions")
    qa_col1, qa_col2, qa_col3, qa_col4, _ = st.columns([1, 1, 1, 1, 2])
    with qa_col1: st.button("Start Focus Session", icon=":material/play_circle:", use_container_width=True, key="qa_focus")
    with qa_col2: st.button("Add New Task", icon=":material/add_circle:", use_container_width=True, key="qa_task")
    with qa_col3: st.button("Open Planner", icon=":material/edit_calendar:", use_container_width=True, key="qa_planner")
    with qa_col4: st.button("Ask AI Doubt", icon=":material/forum:", use_container_width=True, key="qa_ai")
    
    st.markdown("<div style='margin-top: 2rem;'></div>", unsafe_allow_html=True)

    # ── Colored Stats Row ───────────────────────────────────────────────
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
            <div class='card stat-card-blue premium-animate'>
                <div class='stat-label-v2'><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#3b82f6" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="vertical-align: -2px; margin-right: 6px;"><path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1 0-5H20"/></svg> Study Hours Today</div>
                <div class='stat-value-v2'>4.5h</div>
                <div style='font-size: 0.75rem; color: #3b82f6; font-weight: 700; margin-top: 8px;'>+12% vs last week</div>
            </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
            <div class='card stat-card-green premium-animate' style='animation-delay: 0.1s;'>
                <div class='stat-label-v2'><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#22c55e" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="vertical-align: -2px; margin-right: 6px;"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><path d="m9 11 3 3L22 4"/></svg> Tasks Completed</div>
                <div class='stat-value-v2'>8 / 12</div>
                <div style='font-size: 0.75rem; color: #22c55e; font-weight: 700; margin-top: 8px;'>Next: Web Dev Quiz</div>
            </div>
        """, unsafe_allow_html=True)
        
    with col3:
        st.markdown("""
            <div class='card stat-card-purple premium-animate' style='animation-delay: 0.2s;'>
                <div class='stat-label-v2'><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#8b5cf6" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="vertical-align: -2px; margin-right: 6px;"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg> Focus Sessions</div>
                <div class='stat-value-v2'>2h 15m</div>
                <div style='font-size: 0.75rem; color: #8b5cf6; font-weight: 700; margin-top: 8px;'>On track for daily goal</div>
            </div>
        """, unsafe_allow_html=True)
        
    with col4:
        st.markdown("""
            <div class='card stat-card-orange premium-animate' style='animation-delay: 0.3s;'>
                <div class='stat-label-v2'><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#f97316" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="vertical-align: -2px; margin-right: 6px;"><path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.072-2.143-.224-4.054 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.153.433-2.294 1-3a2.5 2.5 0 0 0 2.5 2.5z"/></svg> 5 Day Study Streak!</div>
                <div class='stat-value-v2'>5 days</div>
                <div style='font-size: 0.75rem; color: #f97316; font-weight: 700; margin-top: 8px;'>Keep going to reach 7!</div>
            </div>
        """, unsafe_allow_html=True)
        
    # ── Main Content Grid ───────────────────────────────────────────────
    st.markdown("<div style='margin-top: 1rem;'></div>", unsafe_allow_html=True)
    m_col1, m_col2 = st.columns([1.8, 1])
    
    with m_col1:
        # Today's Study Plan
        st.markdown("""
            <div class='card' style='height: 100%;'>
                <h3 style='margin-top: 0; margin-bottom: 1.5rem; display: flex; align-items: center; font-size: 1.25rem; font-weight: 700; color: #0f172a;'>
                    <svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#475569" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="margin-right: 10px;"><rect width="8" height="4" x="8" y="2" rx="1" ry="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/></svg>
                    Today's Study Plan
                </h3>
                <div class='plan-item' style='margin-bottom: 1rem;'>
                    <div style='display: flex; align-items: center; gap: 15px;'>
                        <div style='background: #dcfce7; color: #22c55e; border-radius: 50%; width: 24px; height: 24px; display: flex; align-items: center; justify-content: center; flex-shrink: 0;'>
                            <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>
                        </div>
                        <div>
                            <div class='plan-text' style='font-weight: 600; color: #1e293b; line-height: 1.2;'>Data Structures</div>
                            <div class='plan-time' style='font-size: 0.8rem; color: #64748b; margin-top: 2px;'>9:00 AM - 10:30 AM</div>
                        </div>
                    </div>
                </div>
                <div class='plan-item' style='margin-bottom: 1rem;'>
                    <div style='display: flex; align-items: center; gap: 15px;'>
                        <div style='background: #dcfce7; color: #22c55e; border-radius: 50%; width: 24px; height: 24px; display: flex; align-items: center; justify-content: center; flex-shrink: 0;'>
                            <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>
                        </div>
                        <div>
                            <div class='plan-text' style='font-weight: 600; color: #1e293b; line-height: 1.2;'>Machine Learning</div>
                            <div class='plan-time' style='font-size: 0.8rem; color: #64748b; margin-top: 2px;'>11:00 AM - 12:30 PM</div>
                        </div>
                    </div>
                </div>
                <div class='plan-item' style='position: relative; padding-left: 12px;'>
                    <div style='position: absolute; left: 0; top: 0; bottom: 0; width: 4px; background: #6366f1; border-radius: 4px;'></div>
                    <div style='display: flex; align-items: center; gap: 11px;'>
                        <div style='background: white; border: 2.5px solid #cbd5e1; border-radius: 50%; width: 24px; height: 24px; flex-shrink: 0;'></div>
                        <div>
                            <div class='plan-text' style='font-weight: 700; color: #6366f1; line-height: 1.2;'>Web Development</div>
                            <div class='plan-time' style='font-size: 0.8rem; color: #64748b; margin-top: 2px;'>2:00 PM - 3:30 PM</div>
                        </div>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)
        
    with m_col2:
        # Weekly Analytics
        st.markdown("<div class='card' style='height: 100%; display: flex; flex-direction: column; gap: 1rem;'>", unsafe_allow_html=True)
        st.markdown("""
            <h3 style='margin-top: 0; margin-bottom: 1rem; display: flex; align-items: center; font-size: 1.25rem; font-weight: 700; color: #0f172a;'>
                <svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#8b5cf6" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="margin-right: 10px;"><line x1="18" x2="18" y1="20" y2="10"/><line x1="12" x2="12" y1="20" y2="4"/><line x1="6" x2="6" y1="20" y2="14"/></svg>
                Weekly Analytics
            </h3>
        """, unsafe_allow_html=True)
        chart_data = pd.DataFrame({
            'Day': ['Tues', 'Wed', 'Thur', 'Fri', 'Sat', 'Sun', 'Mon'],
            'Hours': [3.2, 2.8, 3.5, 4.2, 4.8, 4.0, 5.0]
        })
        st.area_chart(chart_data.set_index('Day'), color="#8b5cf6")
        
        # Bottom Productivity Indicator
        st.markdown("""
            <div style='background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%); border-radius: 16px; padding: 1.25rem; border: 1px solid #e2e8f0; margin-top: auto;'>
                <div style='display: flex; justify-content: space-between; align-items: center;'>
                    <div style='font-weight: 700; color: #1e293b; font-size: 0.85rem; display: flex; align-items: center;'>
                        <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#6366f1" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="margin-right: 6px;"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></svg>
                        Productivity Score
                    </div>
                    <div style='color: #6366f1; font-weight: 800;'>82%</div>
                </div>
                <div style='height: 8px; background: #e2e8f0; border-radius: 4px; margin-top: 10px; overflow: hidden;'>
                    <div style='width: 82%; height: 100%; background: linear-gradient(to right, #6366f1, #a855f7); border-radius: 4px;'></div>
                </div>
            </div>
            </div>
        """, unsafe_allow_html=True)