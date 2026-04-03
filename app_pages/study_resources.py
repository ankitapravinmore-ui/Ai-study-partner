import streamlit as st

def show_study_resources():
    st.markdown("<h1 style='margin-bottom: 0.2rem; font-weight: 800; color: #0f172a;'>Study Resources</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #64748b; font-size: 1.05rem;'>Access curated resources, practice materials, and specific guides for your subjects.</p>", unsafe_allow_html=True)
    st.markdown("<div style='margin-bottom: 2rem;'></div>", unsafe_allow_html=True)
    
    categories = ["Mathematics", "Computer Science", "Physics", "History"]
    tabs = st.tabs(categories)
    
    # Pre-compiled HTML block for identical cards, ensuring perfectly balanced flexbox height mapping
    def render_resource_card(icon, title, desc, btn_text):
        return f"""
        <div class='card' style='height: 100%; display: flex; flex-direction: column; justify-content: space-between;'>
            <div>
                <div style='font-size: 1.8rem; margin-bottom: 0.8rem;'>{icon}</div>
                <h4 style='margin-bottom: 0.5rem; color: #0f172a; font-weight: 700; font-size: 1.05rem;'>{title}</h4>
                <p style='font-size: 0.85rem; color: #64748b; line-height: 1.5; margin-bottom: 1.5rem;'>{desc}</p>
            </div>
            <button style='width: 100%; padding: 0.6rem; background: #eff6ff; color: #6366f1; border: 1px solid #dbeafe; border-radius: 8px; font-weight: 600; cursor: pointer; transition: all 0.2s; font-size: 0.85rem;'>{btn_text}</button>
        </div>
        """
    
    for i, cat in enumerate(categories):
        with tabs[i]:
            st.markdown("<div style='margin-top: 1.5rem;'></div>", unsafe_allow_html=True)
            
            # --- ROW 1 ---
            col1, col2, col3 = st.columns(3)
            with col1:
                st.markdown(render_resource_card("📘", f"{cat} Fundamentals", "Comprehensive guide to basics and deep understanding.", "Download PDF"), unsafe_allow_html=True)
            with col2:
                st.markdown(render_resource_card("🎥", "Video Lectures", "Top rated courses and video content created by industry experts online.", "Watch Now"), unsafe_allow_html=True)
            with col3:
                st.markdown(render_resource_card("📄", "Previous Year Papers", "Download previous exam papers to practice and prepare better.", "Download Papers"), unsafe_allow_html=True)

            st.markdown("<div style='height: 0.8rem;'></div>", unsafe_allow_html=True)

            # --- ROW 2 ---
            col4, col5, col6 = st.columns(3)
            with col4:
                st.markdown(render_resource_card("📝", "Important Formula Sheets", "Quick reference formulas for exams and revision.", "View Formulas"), unsafe_allow_html=True)
            with col5:
                st.markdown(render_resource_card("💻", "Practice Problems", "Solve practice questions to improve problem solving.", "Start Practice"), unsafe_allow_html=True)
            with col6:
                st.markdown(render_resource_card("📚", "Recommended Books", "Top books for deeper understanding of the subject.", "View Books"), unsafe_allow_html=True)

            st.markdown("<div style='height: 0.8rem;'></div>", unsafe_allow_html=True)

            # --- ROW 3 ---
            col7, col8, col9 = st.columns(3)
            with col7:
                st.markdown(render_resource_card("📑", "Quick Cheat Sheets", "Short notes and important concepts for quick revision.", "View Notes"), unsafe_allow_html=True)
            with col8:
                st.empty()
            with col9:
                st.empty()
