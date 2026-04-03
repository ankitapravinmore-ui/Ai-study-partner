import streamlit as st
import pandas as pd
from utils.data_manager import load_user_data, save_user_data

def show_analytics():
    user = st.session_state.user
    data = load_user_data(user)
    
    st.markdown("## 📈 Study <span class='highlight-text'>Analytics</span>", unsafe_allow_html=True)
    
    if not data['subjects']:
        st.info("Add subjects in the Planner tab to see analytics.")
        return

    # Marks Input Section
    st.subheader("Enter Subject Marks")
    cols = st.columns(len(data['subjects']))
    for i, sub in enumerate(data['subjects']):
        with cols[i]:
            mark = st.number_input(f"{sub['name']} (%)", min_value=0, max_value=100, 
                                   value=data['marks'].get(sub['name'], 0), key=f"mark_{sub['name']}")
            if mark != data['marks'].get(sub['name']):
                data['marks'][sub['name']] = mark
                save_user_data(user, data)
                # No rerun here to avoid interrupting input; user can see updates below

    st.divider()

    # Weak Subject Detection
    st.subheader("⚠️ Performance Insights")
    marks_df = pd.DataFrame(list(data['marks'].items()), columns=['Subject', 'Mark'])
    
    if not marks_df.empty:
        weak_subjects = marks_df[marks_df['Mark'] < 50]
        if not weak_subjects.empty:
            st.warning(f"Weak Subjects Detected: {', '.join(weak_subjects['Subject'].tolist())}")
            st.info("Pro Tip: Allocate more study hours to these subjects in the Planner!")
        else:
            st.success("Great job! All subjects are above the 50% threshold.")
    else:
        st.caption("Enter marks above to see performance insights.")

    st.divider()

    # Visualization
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Study Distribution")
        # Bar chart for study hours
        hours_data = pd.DataFrame(data['subjects'])
        if not hours_data.empty:
            st.bar_chart(data=hours_data, x='name', y='hours', color='#4f46e5')
        else:
            st.caption("No subject data available.")

    with col2:
        st.subheader("Marks Overview")
        # Line chart or area chart for marks
        if not marks_df.empty:
            st.area_chart(data=marks_df.set_index('Subject'), color='#06b6d4')
        else:
            st.caption("No marks data available.")

    st.divider()
    
    # Progress Summary (Detailed)
    st.subheader("Overall statistics")
    tasks = data.get("tasks", [])
    if tasks:
        completed = len([t for t in tasks if t.get("completed")])
        total = len(tasks)
        st.write(f"- Total tasks planned: **{total}**")
        st.write(f"- Tasks completed: **{completed}**")
        st.write(f"- Completion rate: **{int(completed/total*100)}%**")
    else:
        st.write("Generate a timetable in the Planner to track completion rates.")
