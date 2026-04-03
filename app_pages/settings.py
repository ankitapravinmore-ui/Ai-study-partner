import streamlit as st

def show_settings():
    st.markdown("<h1>Settings</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: var(--text-muted);'>Manage your preferences</p>", unsafe_allow_html=True)
    
    # Profile Card
    st.markdown("""
        <div class='card'>
            <div style='display: flex; align-items: center; gap: 10px; margin-bottom: 1.5rem;'>
                <span style='color: var(--primary); font-size: 1.25rem;'>👤</span>
                <h3 style='margin: 0;'>Profile</h3>
            </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.text_input("Name", value="Alex Student")
    with col2:
        st.text_input("Email", value=st.session_state.user)
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Notifications Card
    st.markdown("""
        <div class='card'>
            <div style='display: flex; align-items: center; gap: 10px; margin-bottom: 1.5rem;'>
                <span style='color: var(--primary); font-size: 1.25rem;'>🔔</span>
                <h3 style='margin: 0;'>Notifications</h3>
            </div>
    """, unsafe_allow_html=True)
    
    st.toggle("Study reminders", value=True)
    st.toggle("Task deadlines", value=True)
    st.toggle("Weekly reports", value=True)
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Save Button
    col_btn1, col_btn2 = st.columns([1, 4])
    with col_btn1:
        if st.button("Save Changes", type="primary"):
            st.success("Changes saved!")

