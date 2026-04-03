import streamlit as st
import random
import re
import datetime
import time
from utils.data_manager import load_user_data

def get_ai_response(message, subjects):
    msg = message.lower()
    
    if re.search(r"\b(hi|hello|hey|hie|helo)\b", msg):
        return "Hello! How can I help you today? I'm your AI study mentor — ask me anything about your courses, study strategies, or assignments."
        
    elif re.search(r"\b(how to|use|guide|help|tutorial)\b", msg) and "app" in msg:
        return """
Welcome! Here's how to get the most out of **AI Study Partner**:
- **📊 Dashboard**: View your overall progress and upcoming goals.
- **📅 AI Study Planner**: Generate a custom study timetable.
- **🧠 Smart Notes**: Upload content to get AI-powered study summaries.
- **⏱️ Focus Timer**: Use the Pomodoro technique to study efficiently.
        """
        
    elif re.search(r"\b(study|tips|how to study|learn)\b", msg):
        tips = [
            "Break your study sessions into 25-minute Pomodoro blocks.",
            "Try the Feynman technique: explain a concept to someone else to learn it better.",
            "Active recall is better than passive reading. Test yourself!",
            "Make sure you get enough sleep; that's when memory consolidation happens.",
            "Eliminate distractions: keep your phone in another room while studying."
        ]
        return random.choice(tips)

    elif re.search(r"\b(stack|stacks)\b", msg):
        return "A **Stack** is a linear data structure that follows the **LIFO (Last In, First Out)** principle. Think of it like a stack of plates—you can only add or remove a plate from the very top. The two main operations are `push` (add) and `pop` (remove)."
        
    elif subjects and any(re.search(rf"\b{re.escape(sub['name'].lower())}\b", msg) for sub in subjects):
        sub_name = next(sub['name'] for sub in subjects if re.search(rf"\b{re.escape(sub['name'].lower())}\b", msg))
        return f"Focusing on **{sub_name}**? That's a great choice. I recommend solving at least 3 practice problems today to reinforce your understanding."
        
    else:
        return "That's a great question! Let me help you with that. Could you give me a bit more detail so I can provide the best guidance?"

def show_chatbot():
    user = st.session_state.user
    data = load_user_data(user)
    
    st.markdown("""
        <style>
        /* Global Background matching the screenshot */
        .stApp { background-color: #f8fafc !important; }
        [data-testid="stHeader"], [data-testid="stToolbar"], footer { display: none !important; }
        
        /* Remove top padding for flush header */
        .block-container { padding-top: 0 !important; max-width: 900px !important; }

        /* Hide the header anchor link icon globally */
        a.header-anchor { display: none !important; }
        
        /* Typing animation */
        .typing-dots { display: flex; align-items: center; gap: 4px; padding: 4px 0; }
        .typing-dots span { width: 6px; height: 6px; background-color: #94a3b8; border-radius: 50%; display: inline-block; animation: typing 1.4s infinite ease-in-out both; }
        .typing-dots span:nth-child(1) { animation-delay: -0.32s; }
        .typing-dots span:nth-child(2) { animation-delay: -0.16s; }
        @keyframes typing { 0%, 80%, 100% { transform: scale(0); } 40% { transform: scale(1); } }
        

        /* ── Input Box Styling exactly like Screenshot ── */
        div[data-testid="stChatInput"] {
            border-radius: 30px !important;
            border: 2px solid #e0e7ff !important;
            background: white !important;
            padding-right: 6px !important;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05) !important;
        }
        div[data-testid="stChatInput"] textarea {
            color: #4b5563 !important;
            padding-left: 14px !important;
            font-size: 0.95rem !important;
        }
        div[data-testid="stChatInput"] textarea::placeholder {
            color: #94a3b8 !important;
        }
        /* Style the actual chat input send button */
        div[data-testid="stChatInput"] button {
            background: #c4b5fd !important;
            border: none !important;
            border-radius: 50% !important;
            width: 38px !important;
            height: 38px !important;
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
            margin-bottom: 3px !important;
            box-shadow: 0 2px 4px rgba(196, 181, 253, 0.4) !important;
        }
        /* Make icon white instead of default gray */
        div[data-testid="stChatInput"] button svg {
            color: white !important;
            fill: white !important;
            width: 18px !important;
            height: 18px !important;
        }
        
        /* Container styling for the sticky input bar background */
        div[data-testid="stChatInputContainer"] {
            background-color: transparent !important; 
        }
        </style>
    """, unsafe_allow_html=True)

    # ── Header Section directly matching screenshot ───────────────────
    # Wrapped in a full-width container to force the white background
    st.markdown("""
        <div style='background: white; padding: 1.5rem 1rem; border-bottom: 1px solid #e2e8f0; display: flex; align-items: center; justify-content: space-between; margin-left: -50vw; margin-right: -50vw; margin-bottom: 2rem; position: relative;'>
            <div style='max-width: 900px; margin: 0 auto; width: 100%; display: flex; align-items: center; justify-content: space-between;'>
                <div style='display: flex; align-items: center; gap: 15px;'>
                    <div style='position: relative; width: 44px; height: 44px;'>
                        <div style='background: #f3e8ff; width: 44px; height: 44px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 1.4rem;'>🤖</div>
                        <div style='position: absolute; bottom: 0; right: 0; width: 12px; height: 12px; background: #10b981; border: 2px solid white; border-radius: 50%;'></div>
                    </div>
                    <div>
                        <div style='margin: 0; font-size: 1.3rem; font-weight: 800; color: #0f172a; line-height: 1.2;'>AI Mentor</div>
                        <div style='color: #10b981; margin: 0; font-size: 0.8rem; font-weight: 500; display: flex; align-items: center; gap: 4px; margin-top: 2px;'>
                            <span style="display:inline-block; width:6px; height:6px; background:#10b981; border-radius:50%;"></span>Online
                        </div>
                    </div>
                </div>
                <div id="header-logout-target"></div>
            </div>
        </div>
    """, unsafe_allow_html=True)


    if "messages" not in st.session_state or len(st.session_state.messages) == 0:
        st.session_state.messages = [{
            "role": "assistant", 
            "content": "Hello! How can I help you today? I'm your AI study mentor — ask me anything about your courses, study strategies, or assignments.",
            "time": "10:00 AM"
        }]

    # ── Render Chat Messages matching Screenshot Exactly ─────────────
    # Common styles
    bot_avatar_html = "<div style='background: #f3e8ff; color: #000; width: 36px; height: 36px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 1.2rem; flex-shrink: 0;'>🤖</div>"
    user_avatar_html = "<div style='background: #f1f5f9; color: #64748b; width: 36px; height: 36px; border-radius: 50%; display: flex; align-items: center; justify-content: center; flex-shrink: 0;'><svg xmlns='http://www.w3.org/2000/svg' width='18' height='18' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><circle cx='12' cy='12' r='10'/><path d='M8 14s1.5 2 4 2 4-2 4-2'/><line x1='9' y1='9' x2='9.01' y2='9'/><line x1='15' y1='9' x2='15.01' y2='9'/></svg></div>"

    for message in st.session_state.messages:
        if message["role"] == "assistant":
            # Soft rounded rect message bubble, white bg, gray border
            st.markdown(f"""
                <div style='display: flex; gap: 12px; margin-bottom: 1.5rem; max-width: 80%; font-family: "Inter", sans-serif;'>
                    {bot_avatar_html}
                    <div style='display: flex; flex-direction: column;'>
                        <div style='font-size: 0.8rem; font-weight: 600; color: #64748b; margin-bottom: 4px; margin-left: 4px;'>AI Mentor</div>
                        <div style='background: white; padding: 1rem; border-radius: 12px; border: 1px solid #e2e8f0; box-shadow: 0 1px 3px rgba(0,0,0,0.02);'>
                            <div style='color: #1e293b; font-size: 0.95rem; line-height: 1.5;'>{message["content"]}</div>
                            <div style='color: #94a3b8; font-size: 0.65rem; margin-top: 10px; text-align: right;'>{message.get("time", "10:00 AM")}</div>
                        </div>
                    </div>
                </div>
            """, unsafe_allow_html=True)
        else:
            # Solid purple rounded rect message bubble, right aligned
            st.markdown(f"""
                <div style='display: flex; gap: 12px; margin-bottom: 1.5rem; max-width: 80%; margin-left: auto; flex-direction: row-reverse; font-family: "Inter", sans-serif;'>
                    {user_avatar_html}
                    <div style='display: flex; flex-direction: column; align-items: flex-end;'>
                        <div style='font-size: 0.8rem; font-weight: 600; color: #64748b; margin-bottom: 4px; margin-right: 4px;'>You</div>
                        <div style='background: #6f42c1; color: white; padding: 1rem; border-radius: 12px; box-shadow: 0 4px 6px rgba(111, 66, 193, 0.15); min-width: 100px;'>
                            <div style='font-size: 0.95rem; line-height: 1.5;'>{message["content"]}</div>
                            <div style='color: rgba(255,255,255,0.8); font-size: 0.65rem; margin-top: 8px; display: flex; align-items: center; justify-content: flex-end; gap: 4px;'>
                                {message.get("time", "Now")} <span>✓✓</span>
                            </div>
                        </div>
                    </div>
                </div>
            """, unsafe_allow_html=True)

    # ── Chat input handling with Typing Animation ─────────────────────────
    st.markdown("<div style='height: 4rem;'></div>", unsafe_allow_html=True) # Bottom padding
    
    if prompt := st.chat_input("Message AI Mentor..."):
        current_time = datetime.datetime.now().strftime("%H:%M")
        
        # 1. Immediately reflect user's message
        st.markdown(f"""
            <div style='display: flex; gap: 12px; margin-bottom: 1.5rem; max-width: 80%; margin-left: auto; flex-direction: row-reverse; font-family: "Inter", sans-serif;'>
                {user_avatar_html}
                <div style='display: flex; flex-direction: column; align-items: flex-end;'>
                    <div style='font-size: 0.8rem; font-weight: 600; color: #64748b; margin-bottom: 4px; margin-right: 4px;'>You</div>
                    <div style='background: #6f42c1; color: white; padding: 1rem; border-radius: 12px; box-shadow: 0 4px 6px rgba(111, 66, 193, 0.15); min-width: 100px;'>
                        <div style='font-size: 0.95rem; line-height: 1.5;'>{prompt}</div>
                        <div style='color: rgba(255,255,255,0.8); font-size: 0.65rem; margin-top: 8px; display: flex; align-items: center; justify-content: flex-end; gap: 4px;'>
                            {current_time} <span>✓✓</span>
                        </div>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)
        
        st.session_state.messages.append({"role": "user", "content": prompt, "time": current_time})
        
        # 2. Render Typing Animation immediately
        typing_placeholder = st.empty()
        typing_placeholder.markdown(f"""
            <div style='display: flex; gap: 12px; margin-bottom: 1.5rem; max-width: 80%; font-family: "Inter", sans-serif;'>
                {bot_avatar_html}
                <div style='display: flex; flex-direction: column;'>
                    <div style='font-size: 0.8rem; font-weight: 600; color: #64748b; margin-bottom: 4px; margin-left: 4px;'>AI Mentor</div>
                    <div style='background: white; padding: 1rem; border-radius: 12px; border: 1px solid #e2e8f0; box-shadow: 0 1px 3px rgba(0,0,0,0.02);'>
                        <div class="typing-dots"><span></span><span></span><span></span></div>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)
        
        time.sleep(1.8)
        
        # 3. Destroy indicator and fetch real response
        typing_placeholder.empty()
        response = get_ai_response(prompt, data.get("subjects", []))
        resp_time = datetime.datetime.now().strftime("%H:%M")
        st.session_state.messages.append({"role": "assistant", "content": response, "time": resp_time})
        st.rerun()

if __name__ == "__main__":
    show_chatbot()
