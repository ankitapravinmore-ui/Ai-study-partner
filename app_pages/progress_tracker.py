import streamlit as st

def show_progress_tracker():
    st.markdown("<h1>Progress Tracker</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: var(--text-muted);'>Track your academic progress over time</p>", unsafe_allow_html=True)
    
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("<h3>📈 Monthly Study Trend</h3>", unsafe_allow_html=True)
    import pandas as pd
    import numpy as np
    chart_data = pd.DataFrame(
        np.random.randn(20, 3),
        columns=['Math', 'Physics', 'History']
    )
    st.line_chart(chart_data)
    st.markdown("</div>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("<h3>🏆 Milestones</h3>", unsafe_allow_html=True)
        st.write("✅ Finished 10 tasks")
        st.write("✅ 5 day streak")
        st.write("⭕ Complete 20 hours")
        st.markdown("</div>", unsafe_allow_html=True)
    with col2:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("<h3>🎯 Target Score</h3>", unsafe_allow_html=True)
        st.metric("Probability of A", "85%", "+5%")
        st.markdown("</div>", unsafe_allow_html=True)

