import streamlit as st

def show_daily_tasks():
    st.markdown("<h1>Daily Tasks</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: var(--text-muted);'>Stay on top of your responsibilities</p>", unsafe_allow_html=True)
    
    st.markdown("""
        <div class='card'>
            <h3>✅ Tasks for Today</h3>
            <div style='display: flex; flex-direction: column; gap: 1rem; margin-top: 1rem;'>
                <div style='display: flex; align-items: center; gap: 1rem; padding: 0.75rem; background: #f8fafc; border-radius: 8px;'>
                    <input type='checkbox'> <span>Complete Math assignment</span>
                </div>
                <div style='display: flex; align-items: center; gap: 1rem; padding: 0.75rem; background: #f8fafc; border-radius: 8px;'>
                    <input type='checkbox'> <span>Read Biology chapter 4</span>
                </div>
                <div style='display: flex; align-items: center; gap: 1rem; padding: 0.75rem; background: #f8fafc; border-radius: 8px;'>
                    <input type='checkbox'> <span>Prepare for Quiz</span>
                </div>
            </div>
            <div style='margin-top: 1.5rem;'>
                <button style='width: 100%; padding: 0.75rem; background: var(--primary); color: white; border: none; border-radius: 8px; font-weight: 600; cursor: pointer;'>+ Add New Task</button>
            </div>
        </div>
    """, unsafe_allow_html=True)

