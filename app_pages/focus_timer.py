import streamlit as st
import streamlit.components.v1 as components

def show_focus_timer():
    st.markdown("<h1 style='margin-bottom: 0.2rem; font-weight: 800; color: #0f172a;'>Focus Timer</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #64748b; font-size: 1.05rem;'>Disciplined study system to maximize your focus and productivity.</p>", unsafe_allow_html=True)
    st.markdown("<div style='margin-bottom: 2rem;'></div>", unsafe_allow_html=True)

    # ── Initialize State ────────────────────────────────────────────────
    if "focus_sessions" not in st.session_state:
        st.session_state.focus_sessions = 4
    if "focus_minutes" not in st.session_state:
        st.session_state.focus_minutes = 100 # 1h 40m

    hours = st.session_state.focus_minutes // 60
    mins = st.session_state.focus_minutes % 60
    time_str = f"{hours}h {mins}m" if hours > 0 else f"{mins}m"

    # ── Focus Analytics Row ─────────────────────────────────────────────
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"""
            <div class='card' style='background: #eff6ff; border: 1px solid #dbeafe;'>
                <div style='font-size: 0.85rem; font-weight: 700; color: #3b82f6; margin-bottom: 8px;'>🎯 Sessions Today</div>
                <div style='font-size: 1.8rem; font-weight: 800; color: #1e3a8a;'>{st.session_state.focus_sessions}</div>
            </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
            <div class='card' style='background: #f5f3ff; border: 1px solid #ede9fe;'>
                <div style='font-size: 0.85rem; font-weight: 700; color: #8b5cf6; margin-bottom: 8px;'>⏳ Total Focus Time</div>
                <div style='font-size: 1.8rem; font-weight: 800; color: #4c1d95;'>{time_str}</div>
            </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
            <div class='card' style='background: #f0fdf4; border: 1px solid #dcfce7;'>
                <div style='font-size: 0.85rem; font-weight: 700; color: #22c55e; margin-bottom: 8px;'>🔥 Current Streak</div>
                <div style='font-size: 1.8rem; font-weight: 800; color: #14532d;'>3 Days</div>
            </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown("""
            <div class='card' style='background: #fff7ed; border: 1px solid #ffedd5;'>
                <div style='font-size: 0.85rem; font-weight: 700; color: #f97316; margin-bottom: 8px;'>📈 Productivity</div>
                <div style='font-size: 1.4rem; font-weight: 800; color: #9a3412; margin-top: 5px;'>Highly Focused</div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='margin-bottom: 2.5rem;'></div>", unsafe_allow_html=True)

    # ── Client-Side JS Timer Component ──────────────────────────────────
    timer_html = """
    <!DOCTYPE html>
    <html>
    <head>
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet">
        <style>
            body { font-family: 'Inter', sans-serif; display: flex; flex-direction: column; align-items: center; justify-content: center; height: 100vh; margin: 0; background: transparent; }
            .timer-container { background: white; padding: 3rem 4rem; border-radius: 24px; box-shadow: 0 10px 25px -5px rgba(0,0,0,0.05); border: 1px solid #f1f5f9; text-align: center; width: 100%; max-width: 400px; box-sizing: border-box; }
            .time-display { font-size: 5.5rem; font-weight: 800; color: #0f172a; margin: 1.5rem 0; letter-spacing: -0.04em; font-variant-numeric: tabular-nums; }
            .controls { display: flex; gap: 15px; justify-content: center; }
            .btn { padding: 0.8rem 2rem; border-radius: 12px; font-size: 1.1rem; font-weight: 700; border: none; cursor: pointer; transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1); outline: none; }
            .btn-start { background: linear-gradient(135deg, #6366f1 0%, #4f46e5 100%); color: white; box-shadow: 0 4px 12px rgba(99,102,241,0.25); }
            .btn-start:hover { transform: translateY(-2px); box-shadow: 0 6px 16px rgba(99,102,241,0.35); }
            .btn-start:active { transform: translateY(0); }
            .btn-reset { background: #f1f5f9; color: #64748b; }
            .btn-reset:hover { background: #e2e8f0; color: #475569; }
            .badge { display: inline-block; background: #e0e7ff; color: #4f46e5; padding: 0.4rem 1.2rem; border-radius: 100px; font-size: 0.85rem; font-weight: 700; letter-spacing: 0.05em; text-transform: uppercase; }
        </style>
    </head>
    <body>
        <div class="timer-container">
            <div class="badge">Pomodoro Mode</div>
            <div class="time-display" id="time">25:00</div>
            <div class="controls">
                <button class="btn btn-start" id="startBtn" onclick="toggleTimer()">START</button>
                <button class="btn btn-reset" onclick="resetTimer()">RESET</button>
            </div>
            <div style="margin-top: 1.5rem; color: #94a3b8; font-size: 0.8rem; cursor: pointer; display: flex; align-items: center; justify-content: center; gap: 5px; transition: color 0.2s;" onclick="chime.play()" onmouseover="this.style.color='#6366f1'" onmouseout="this.style.color='#94a3b8'">
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/></svg>
                <span>Test Alarm Sound</span>
            </div>
        </div>

        <script>
            let duration = 25 * 60;
            let timeRemaining = duration;
            let interval = null;
            let isRunning = false;
            // Short, non-intrusive elegant bell sound
            const chime = new Audio("https://cdn.freesound.org/previews/411/411088_5121236-lq.mp3");

            function updateDisplay() {
                let m = Math.floor(timeRemaining / 60);
                let s = timeRemaining % 60;
                document.getElementById("time").innerText = 
                    (m < 10 ? "0" + m : m) + ":" + (s < 10 ? "0" + s : s);
            }

            function toggleTimer() {
                if (isRunning) {
                    clearInterval(interval);
                    document.getElementById("startBtn").innerText = "RESUME";
                    isRunning = false;
                } else {
                    isRunning = true;
                    document.getElementById("startBtn").innerText = "PAUSE";
                    interval = setInterval(() => {
                        timeRemaining--;
                        updateDisplay();
                        if (timeRemaining <= 0) {
                            clearInterval(interval);
                            chime.play();
                            isRunning = false;
                            document.getElementById("startBtn").innerText = "START";
                            timeRemaining = duration; // Auto reset visually
                        }
                    }, 1000);
                }
            }

            function resetTimer() {
                clearInterval(interval);
                isRunning = false;
                timeRemaining = duration;
                document.getElementById("startBtn").innerText = "START";
                updateDisplay();
            }
        </script>
    </body>
    </html>
    """
    
    components.html(timer_html, height=420)

    # ── Log Session Action ──────────────────────────────────────────────
    st.markdown("<div style='text-align: center; margin-top: -1rem;'>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1, 1, 1])
    with c2:
        if st.button("✅ Log Completed Session (+25m)", use_container_width=True, type="primary"):
            st.session_state.focus_sessions += 1
            st.session_state.focus_minutes += 25
            st.rerun()
    st.markdown("""
        <p style='text-align: center; color: #94a3b8; font-size: 0.85rem; margin-top: 10px;'>
            Click the button above to officially save your session and boost your Daily Stats!
        </p>
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)
