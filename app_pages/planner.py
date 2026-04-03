import streamlit as st
from utils.data_manager import load_user_data, save_user_data
import random

def show_planner():
    user = st.session_state.user
    data = load_user_data(user)
    
    # ── Header ───────────────────────────────────────────────────
    st.markdown("""
        <div style='margin-bottom: 2rem;'>
            <h1 style='margin: 0; font-size: 2rem; font-weight: 800; color: #0f172a;'>AI Study Planner</h1>
            <p style='color: #64748b; margin-top: 4px; font-weight: 500;'>Create and manage your optimized study schedule</p>
        </div>
    """, unsafe_allow_html=True)
    
    # ── Top Stats row ───────────────────────────────────────────
    stat_col1, stat_col2, stat_col3 = st.columns(3)
    
    total_sub = len(data.get('subjects', []))
    total_hours = sum(s.get('hours', 0) for s in data.get('subjects', []))
    tasks_today = len([t for t in data.get('tasks', []) if t.get('day') == datetime.datetime.now().strftime('%A')]) if 'tasks' in data else 0
    
    with stat_col1:
        st.markdown(f"""
            <div class='card' style='display: flex; align-items: center; gap: 15px; padding: 1.25rem;'>
                <div style='background: #f5f3ff; color: #6366f1; width: 42px; height: 42px; border-radius: 10px; display: flex; align-items: center; justify-content: center; font-size: 1.2rem;'>📖</div>
                <div>
                    <div style='font-size: 1.5rem; font-weight: 800; color: #0f172a;'>{total_sub}</div>
                    <div style='font-size: 0.75rem; color: #64748b; font-weight: 600;'>Total Subjects</div>
                </div>
            </div>
        """, unsafe_allow_html=True)
        
    with stat_col2:
        st.markdown(f"""
            <div class='card' style='display: flex; align-items: center; gap: 15px; padding: 1.25rem;'>
                <div style='background: #f0fdf4; color: #22c55e; width: 42px; height: 42px; border-radius: 10px; display: flex; align-items: center; justify-content: center; font-size: 1.2rem;'>⏱️</div>
                <div>
                    <div style='font-size: 1.5rem; font-weight: 800; color: #0f172a;'>{total_hours}h</div>
                    <div style='font-size: 0.75rem; color: #64748b; font-weight: 600;'>Weekly Hours</div>
                </div>
            </div>
        """, unsafe_allow_html=True)
        
    with stat_col3:
        st.markdown(f"""
            <div class='card' style='display: flex; align-items: center; gap: 15px; padding: 1.25rem;'>
                <div style='background: #fff7ed; color: #f97316; width: 42px; height: 42px; border-radius: 10px; display: flex; align-items: center; justify-content: center; font-size: 1.2rem;'>📝</div>
                <div>
                    <div style='font-size: 1.5rem; font-weight: 800; color: #0f172a;'>{tasks_today}</div>
                    <div style='font-size: 0.75rem; color: #64748b; font-weight: 600;'>Tasks Today</div>
                </div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='margin-top: 1rem;'></div>", unsafe_allow_html=True)
    
    col_add, col_list = st.columns([1, 1.2])
    
    with col_add:
        st.markdown("<div class='card' style='height: 100%;'>", unsafe_allow_html=True)
        st.write("#### ➕ Add Subject")
        new_subject = st.text_input("SUBJECT NAME", placeholder="e.g. Mathematics", key="new_sub_name")
        available_hours = st.number_input("AVAILABLE HOURS (PER WEEK)", min_value=1, max_value=40, value=5, key="new_sub_hours")
        
        st.markdown("<div style='margin-top: 1.5rem;'></div>", unsafe_allow_html=True)
        if st.button("Add Subject", use_container_width=True, type="primary"):
            if new_subject and new_subject not in [s['name'] for s in data['subjects']]:
                data['subjects'].append({"name": new_subject, "hours": available_hours})
                save_user_data(user, data)
                st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    with col_list:
        st.markdown("<div class='card' style='height: 100%;'>", unsafe_allow_html=True)
        st.write("#### 📚 Your Subjects")
        if not data['subjects']:
            st.info("No subjects added yet.")
        else:
            dots = ['dot-phy', 'dot-che', 'dot-mat', 'dot-bio', 'dot-other']
            for i, sub in enumerate(data['subjects']):
                dot_class = dots[i % len(dots)]
                st.markdown(f"""
                    <div class='sub-tag'>
                        <div style='display: flex; align-items: center;'>
                            <span class='sub-dot {dot_class}'></span>
                            <span style='font-weight: 600; color: #1e293b;'>{sub['name']}</span>
                        </div>
                        <div style='font-size: 0.8rem; color: #64748b;'>{sub['hours']} hrs/week</div>
                    </div>
                """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    # ── AI Timetable Generator ──────────────────────────────────────────
    st.markdown("<div style='margin-top: 2rem;'></div>", unsafe_allow_html=True)
    st.write("#### ✨ AI Smart Timetable")
    if st.button("🪄 Generate AI Timetable", use_container_width=True, type="secondary"):
        if not data['subjects']:
            st.warning("Please add some subjects first!")
        else:
            with st.spinner("Analyzing subjects and generating optimal schedule..."):
                new_tasks = []
                days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
                for sub in data['subjects']:
                    tasks_per_sub = max(1, sub['hours'] // 2)
                    for _ in range(tasks_per_sub):
                        day = random.choice(days)
                        new_tasks.append({
                            "name": f"Study {sub['name']}",
                            "day": day,
                            "completed": False
                        })
                data['tasks'] = new_tasks
                save_user_data(user, data)
                st.rerun()

    # ── Daily Task Tracker ──────────────────────────────────────────────
    st.markdown("<div style='margin-top: 2rem;'></div>", unsafe_allow_html=True)
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.write("#### ✅ Daily Task Tracker")
    
    days_list = ["All", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    if 'planner_day' not in st.session_state: st.session_state.planner_day = "All"
    
    day_cols = st.columns(len(days_list))
    for i, d in enumerate(days_list):
        if day_cols[i].button(d, key=f"day_p_{d}", use_container_width=True, type="primary" if st.session_state.planner_day == d else "secondary"):
            st.session_state.planner_day = d
            st.rerun()

    st.markdown("<div style='margin-top: 1.5rem;'></div>", unsafe_allow_html=True)
    
    if not data.get('tasks'):
        st.info("No tasks generated yet. Click 'Generate AI Timetable' above.")
    else:
        filtered_tasks = data['tasks']
        if st.session_state.planner_day != "All":
            filtered_tasks = [t for t in data['tasks'] if t.get('day') == st.session_state.planner_day]
            
        for i, task in enumerate(data['tasks']):
            # Keep original index for checkbox logic
            if st.session_state.planner_day != "All" and task.get('day') != st.session_state.planner_day:
                continue
                
            t_col1, t_col2 = st.columns([1, 10])
            is_completed = t_col1.checkbox("", value=task.get('completed', False), key=f"t_p_{i}")
            if is_completed != task.get('completed'):
                data['tasks'][i]['completed'] = is_completed
                save_user_data(user, data)
                st.rerun()
            
            text_style = "text-decoration: line-through; color: #94a3b8;" if is_completed else "color: #1e293b; font-weight: 500;"
            t_col2.markdown(f"""
                <div style='display: flex; justify-content: space-between; align-items: center;'>
                    <span style='{text_style}'>{task['name']}</span>
                    <span style='font-size: 0.75rem; color: #64748b;'>{task['day']}</span>
                </div>
            """, unsafe_allow_html=True)
            st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

import datetime