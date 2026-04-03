import streamlit as st
import time

def show_smart_notes():
    # Initialize session state for generated notes
    if "generated_notes" not in st.session_state:
        st.session_state.generated_notes = None

    # Apply Card styling securely to the Main Columns via CSS, avoiding broken Markdown tags around custom components
    st.markdown("""
        <style>
        /* Target the two main columns to act as unified cards */
        div[data-testid="column"] {
            background: white !important;
            padding: 2.5rem !important;
            border-radius: 20px !important;
            box-shadow: 0 4px 20px rgba(0,0,0,0.03) !important;
            border: 1px solid #f1f5f9 !important;
        }
        
        /* Nullify the card style for nested columns (like the button rows) */
        div[data-testid="column"] div[data-testid="column"] {
            background: transparent !important;
            padding: 0 !important;
            border-radius: 0 !important;
            box-shadow: none !important;
            border: none !important;
            height: auto !important;
        }

        /* MAGIC OVERLAY: Hide native uploader dropzone but keep it clickable over our custom HTML */
        div[data-testid="stFileUploader"] {
            margin-top: calc(-150px - 2rem) !important;
            margin-bottom: 1.5rem !important; 
            position: relative;
            z-index: 10;
        }
        [data-testid="stFileUploaderDropzone"] {
            opacity: 0 !important;
            height: 150px !important;
            min-height: 150px !important;
            padding: 0 !important;
            background: transparent !important;
            border: none !important;
            cursor: pointer !important;
        }
        [data-testid="stFileUploaderFileInfo"] {
            margin-top: 2.5rem !important;
        }

        /* Generate Button premium gradient style */
        div.stButton > button[key="generate_btn"] {
            background: linear-gradient(135deg, #7c3aed 0%, #6366f1 100%) !important;
            color: white !important;
            border: none !important;
            padding: 0.8rem 0 !important;
            font-size: 1.15rem !important;
            font-weight: 700 !important;
            border-radius: 12px !important;
            box-shadow: 0 4px 15px rgba(124, 58, 237, 0.3) !important;
            transition: all 0.2s ease !important;
        }
        div.stButton > button[key="generate_btn"]:hover {
            box-shadow: 0 6px 20px rgba(124, 58, 237, 0.4) !important;
            transform: translateY(-2px) !important;
        }
        
        /* Standard action buttons */
        div.stButton > button.secondary {
            border-radius: 12px !important;
            font-weight: 600 !important;
        }
        </style>
    """, unsafe_allow_html=True)

    # ── Header ───────────────────────────────────────────────────
    st.markdown("""
        <div style='margin-bottom: 2rem;'>
            <h1 style='margin: 0; font-size: 2.2rem; font-weight: 800; color: #0f172a; display: flex; align-items: center; gap: 12px;'>
                <svg xmlns="http://www.w3.org/2000/svg" width="45" height="45" viewBox="0 0 24 24" fill="#eef2ff" stroke="#4f46e5" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 5a3 3 0 1 0-5.997.125 4 4 0 0 0-2.526 5.77 4 4 0 0 0 .556 6.588A4 4 0 1 0 12 18Z"/><path d="M12 5a3 3 0 1 1 5.997.125 4 4 0 0 1 2.526 5.77 4 4 0 0 1-.556 6.588A4 4 0 1 1 12 18Z"/><path d="M15 13a4.5 4.5 0 0 1-3-4 4.5 4.5 0 0 1-3 4"/><path d="M17.599 6.5a3 3 0 0 0 .399-1.375"/><path d="M6.003 5.125A3 3 0 0 0 6.401 6.5"/><path d="M3.477 10.896a4 4 0 0 1 .585-.396"/><path d="M19.938 10.5a4 4 0 0 1 .585.396"/><path d="M6 18a4 4 0 0 1-1.967-.516"/><path d="M19.967 17.484A4 4 0 0 1 18 18"/></svg>
                Smart AI Notes Generator
            </h1>
            <p style='color: #64748b; margin-top: 6px; font-weight: 500; font-size: 1.1rem;'>Generate structured notes from your study material instantly</p>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1], gap="large")
    
    with col1:
        # Input Section
        st.markdown("""
            <div style='display: flex; align-items: center; gap: 12px; margin-bottom: 1.5rem;'>
                <div style='background: #f1f5f9; color: #0f172a; width: 36px; height: 36px; border-radius: 8px; display: flex; align-items: center; justify-content: center;'>
                    <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="currentColor" stroke="none"><path d="M12 12c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm0 2c-2.67 0-8 1.34-8 4v2h16v-2c0-2.66-5.33-4-8-4z"/></svg>
                </div>
                <h3 style='margin: 0; font-size: 1.4rem; font-weight: 700; color: #0f172a;'>Input</h3>
            </div>
            
            <div style='border: 2px dashed #c7d2fe; background-color: #f8fafc; border-radius: 12px; height: 150px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: center; align-items: center; margin-bottom: 2rem; position: relative; z-index: 1;'>
                <div style='margin-bottom: 10px;'>
                    <div style='background: white; border: 2px solid #94a3b8; border-radius: 6px; padding: 6px; display: inline-flex;'>
                        <svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#6366f1" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z"/><polyline points="14 2 14 8 20 8"/><path d="M12 12v6"/><path d="m15 15-3-3-3 3"/></svg>
                    </div>
                </div>
                <div style='color: #0f172a; font-weight: 700; font-size: 1.15rem; display: inline-flex; align-items: center; gap: 8px;'>Drag & Drop your PDF here</div>
                <div style='color: #ef4444; font-weight: 600; font-size: 0.9rem; margin-top: 4px;'>or click to upload</div>
            </div>
        """, unsafe_allow_html=True)
        
        uploaded_file = st.file_uploader("Upload content", type=["pdf", "docx", "txt"], label_visibility="collapsed")
        
        st.markdown("<div style='text-align: center; margin: 1.5rem 0 1rem 0; color: #64748b; font-size: 0.9rem; font-weight: 500;'>Or paste your text content here...</div>", unsafe_allow_html=True)
        
        text_input = st.text_area("Content", placeholder="Enter your text here...", label_visibility="collapsed", height=80)
        
        st.markdown("<div style='height: 1.5rem;'></div>", unsafe_allow_html=True)
        
        if st.button("Generate Notes", icon=":material/auto_awesome:", use_container_width=True, type="primary", key="generate_btn"):
            if not text_input and not uploaded_file:
                st.warning("Please provide some content to generate notes.")
            else:
                with st.spinner("Analyzing and Generating..."):
                    time.sleep(2)
                    source_name = uploaded_file.name if uploaded_file else "Pasted Text"
                    st.session_state.generated_notes = f"""
<div style="font-family: inherit; color: #1e293b;">
<h3 style="color: #6366f1; margin-top: 0; font-size: 1.15rem;">💡 Study Summary: {source_name}</h3>
<hr style="border: 0; border-top: 1px solid #e2e8f0; margin: 1rem 0;">
<h4 style="color: #0f172a; margin-top: 1rem; font-size: 1rem;">📌 Key Concepts</h4>
<ol style="margin-bottom: 1rem; color: #334155; font-size: 0.95rem;">
<li><b>Core Theme</b>: Analysis of the provided material focusing on fundamental principles.</li>
<li><b>Contextual Background</b>: Historical or theoretical setting of the topic.</li>
<li><b>Advanced Applications</b>: Practical use cases and real-world implications.</li>
</ol>
<h4 style="color: #0f172a; margin-top: 1rem; font-size: 1rem;">📝 Detailed Notes</h4>
<ul style="margin-bottom: 1rem; color: #334155; font-size: 0.95rem;">
<li><b>Point A</b>: Discussion on the primary drivers of the topic.</li>
<li><b>Point B</b>: Examination of the conflicting theories and paradigms.</li>
<li><b>Point C</b>: Synthesizing the data to reach a comprehensive conclusion.</li>
</ul>
<h4 style="color: #0f172a; margin-top: 1rem; font-size: 1rem;">🎓 Exam preparation tips</h4>
<ul style="margin-bottom: 1.5rem; color: #334155; font-size: 0.95rem;">
<li>Focus on the relationship between Concept 1 and Concept 2.</li>
<li>Remember the specific dates or formulas related to Section B.</li>
<li>Be prepared to discuss the practical application of the synthesis.</li>
</ul>
<hr style="border: 0; border-top: 1px solid #e2e8f0; margin: 1.5rem 0 1rem 0;">
<p style="font-size: 0.85rem; color: #64748b; margin-bottom: 0;"><i>Generated by AI Study Partner on {time.strftime('%Y-%m-%d %H:%M:%S')}</i></p>
</div>
"""
                    st.rerun()

    with col2:
        # Generated Notes Section
        # We explicitly assemble the HTML without indentation to prevent Streamlit Markdown 
        # from interpreting indented html lines as <pre><code> blocks!
        
        empty_state = "<ul style='color: #475569; font-size: 1.05rem; line-height: 2.2; padding-left: 1.5rem; margin-bottom: 0;'><li>Key Points</li><li>Important Definitions</li><li>Summary</li><li>Exam Tips</li></ul>"
        notes_html = st.session_state.generated_notes if st.session_state.generated_notes else empty_state
        
        html_block = f"""
<div style='display: flex; align-items: center; justify-content: space-between; margin-bottom: 2rem;'>
<div style='display: flex; align-items: center; gap: 12px;'>
<div style='background: #f0fdf4; color: #0f172a; width: 36px; height: 36px; border-radius: 8px; display: flex; align-items: center; justify-content: center;'>
<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z"/><polyline points="14 2 14 8 20 8"/><line x1="16" x2="8" y1="13" y2="13"/><line x1="16" x2="8" y1="17" y2="17"/><line x1="10" x2="8" y1="9" y2="9"/></svg>
</div>
<h3 style='margin: 0; font-size: 1.4rem; font-weight: 700; color: #0f172a;'>Generated Notes</h3>
</div>
</div>

<div style='background: white; border: 1px solid #f1f5f9; border-radius: 12px; padding: 1.5rem; margin-bottom: 2rem; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05); min-height: 250px;'>
<div style='display: flex; align-items: center; gap: 10px; margin-bottom: 1.5rem; border-bottom: 1px solid #f1f5f9; padding-bottom: 1rem;'>
<svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z"/><polyline points="14 2 14 8 20 8"/><line x1="16" x2="8" y1="13" y2="13"/><line x1="16" x2="8" y1="17" y2="17"/><line x1="10" x2="8" y1="9" y2="9"/></svg>
<span style='font-weight: 700; color: #0f172a; font-size: 1.2rem;'>Your AI Generated Notes</span>
</div>
{notes_html}
</div>
"""
        st.markdown(html_block, unsafe_allow_html=True)
        
        # Flex growth equivalent to push buttons to bottom
        st.markdown("<div style='flex-grow: 1;'></div>", unsafe_allow_html=True)
        
        c1, c2, c3 = st.columns(3)
        with c1: st.button("Download PDF", icon=":material/download:", use_container_width=True)
        with c2: st.button("Copy Notes", icon=":material/content_copy:", use_container_width=True)
        with c3: st.button("Export to DOCX", icon=":material/description:", use_container_width=True)
