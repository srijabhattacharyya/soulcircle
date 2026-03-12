import streamlit as st
import google.generativeai as genai
from datetime import datetime
import json

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="SoulCircle – Mental Wellness",
    page_icon="🌙",
    layout="centered",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: #0f0e17;
    color: #fffffe;
}

.stApp {
    background: linear-gradient(135deg, #0f0e17 0%, #1a1330 50%, #0f1a2e 100%);
    min-height: 100vh;
}

h1, h2, h3 {
    font-family: 'DM Serif Display', serif;
    color: #fffffe;
}

.hero-title {
    font-family: 'DM Serif Display', serif;
    font-size: 3rem;
    background: linear-gradient(135deg, #a78bfa, #f0abfc, #7dd3fc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.2rem;
    line-height: 1.1;
}

.hero-sub {
    color: #94a3b8;
    font-size: 1.05rem;
    font-weight: 300;
    margin-bottom: 2rem;
}

.mood-card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(167,139,250,0.2);
    border-radius: 16px;
    padding: 1.2rem 1.5rem;
    margin: 0.5rem 0;
    cursor: pointer;
    transition: all 0.2s ease;
}

.mood-card:hover {
    background: rgba(167,139,250,0.1);
    border-color: rgba(167,139,250,0.5);
}

.section-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 20px;
    padding: 1.8rem;
    margin: 1.2rem 0;
}

.chat-user {
    background: linear-gradient(135deg, #4f46e5, #7c3aed);
    border-radius: 18px 18px 4px 18px;
    padding: 0.9rem 1.2rem;
    margin: 0.5rem 0 0.5rem 3rem;
    font-size: 0.95rem;
    line-height: 1.5;
}

.chat-ai {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 18px 18px 18px 4px;
    padding: 0.9rem 1.2rem;
    margin: 0.5rem 3rem 0.5rem 0;
    font-size: 0.95rem;
    line-height: 1.6;
    color: #e2e8f0;
}

.journal-entry {
    background: rgba(255,255,255,0.03);
    border-left: 3px solid #a78bfa;
    border-radius: 0 12px 12px 0;
    padding: 1rem 1.2rem;
    margin: 0.6rem 0;
    font-size: 0.9rem;
    color: #94a3b8;
}

.stTextInput > div > div > input,
.stTextArea > div > div > textarea {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    border-radius: 12px !important;
    color: #fffffe !important;
    font-family: 'DM Sans', sans-serif !important;
}

.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: rgba(167,139,250,0.5) !important;
    box-shadow: 0 0 0 3px rgba(167,139,250,0.1) !important;
}

.stButton > button {
    background: linear-gradient(135deg, #4f46e5, #7c3aed) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 500 !important;
    padding: 0.6rem 1.5rem !important;
    transition: all 0.2s ease !important;
}

.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 8px 25px rgba(124,58,237,0.4) !important;
}

.stSelectbox > div > div {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    border-radius: 12px !important;
    color: #fffffe !important;
}

.stTabs [data-baseweb="tab-list"] {
    background: rgba(255,255,255,0.03) !important;
    border-radius: 12px !important;
    padding: 4px !important;
    gap: 4px !important;
}

.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    color: #94a3b8 !important;
    border-radius: 8px !important;
    font-family: 'DM Sans', sans-serif !important;
}

.stTabs [aria-selected="true"] {
    background: rgba(124,58,237,0.3) !important;
    color: #fffffe !important;
}

div[data-testid="stVerticalBlock"] > div:has(> .element-container > div[data-testid="stMarkdownContainer"] > .hero-title) {
    text-align: center;
}

.streak-badge {
    display: inline-block;
    background: linear-gradient(135deg, #f59e0b, #ef4444);
    border-radius: 20px;
    padding: 0.3rem 0.9rem;
    font-size: 0.85rem;
    font-weight: 500;
    margin: 0.3rem 0;
}

.tip-card {
    background: linear-gradient(135deg, rgba(167,139,250,0.1), rgba(240,171,252,0.05));
    border: 1px solid rgba(167,139,250,0.2);
    border-radius: 16px;
    padding: 1.2rem 1.5rem;
    margin: 0.8rem 0;
}
</style>
""", unsafe_allow_html=True)

# ── Session state init ────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "journal_entries" not in st.session_state:
    st.session_state.journal_entries = []
if "mood_log" not in st.session_state:
    st.session_state.mood_log = []
if "api_key_set" not in st.session_state:
    st.session_state.api_key_set = False

# ── API Key setup ─────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 🔑 Setup")
    api_key = st.text_input("Gemini API Key", type="password",
                             placeholder="Paste your key here",
                             help="Get free key at aistudio.google.com")
    if api_key:
        genai.configure(api_key=api_key)
        st.session_state.api_key_set = True
        st.success("✓ Connected")

    st.markdown("---")
    st.markdown("### 🌙 SoulCircle")
    st.markdown("*A safe space for your mind.*")
    st.markdown("---")
    st.markdown("**Features**")
    st.markdown("- 💬 AI Wellness Chat")
    st.markdown("- 📔 Daily Journal")
    st.markdown("- 🎯 Mood Tracker")
    st.markdown("- 🌿 Coping Toolkit")
    st.markdown("---")

    if st.session_state.mood_log:
        st.markdown(f"**Mood entries:** {len(st.session_state.mood_log)}")
    if st.session_state.journal_entries:
        st.markdown(f"**Journal entries:** {len(st.session_state.journal_entries)}")

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown('<div class="hero-title">SoulCircle</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-sub">Your gentle space for mental wellness ✦ Reflect. Breathe. Grow.</div>', unsafe_allow_html=True)

# ── Tabs ──────────────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs(["💬 Chat", "📔 Journal", "🎯 Mood", "🌿 Toolkit"])

# ── TAB 1: Chat ───────────────────────────────────────────────────────────────
with tab1:
    st.markdown("#### Talk to your wellness companion")
    st.markdown('<p style="color:#94a3b8;font-size:0.9rem;">Speak freely. This is a judgment-free space.</p>', unsafe_allow_html=True)

    if not st.session_state.api_key_set:
        st.info("👈 Add your Gemini API key in the sidebar to start chatting.")
    else:
        # Display messages
        for msg in st.session_state.messages:
            if msg["role"] == "user":
                st.markdown(f'<div class="chat-user">🧑 {msg["content"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="chat-ai">🌙 {msg["content"]}</div>', unsafe_allow_html=True)

        # Input
        user_input = st.text_input("How are you feeling?", placeholder="Share what's on your mind...", key="chat_input")

        col1, col2 = st.columns([1, 4])
        with col1:
            send = st.button("Send ✦")
        with col2:
            if st.button("Clear chat"):
                st.session_state.messages = []
                st.rerun()

        if send and user_input.strip():
            st.session_state.messages.append({"role": "user", "content": user_input})

            system_prompt = """You are a warm, empathetic mental wellness companion named Luna. 
            You provide emotional support, gentle guidance, and evidence-based coping strategies.
            You are NOT a replacement for professional therapy. 
            Always be compassionate, non-judgmental, and encouraging.
            Keep responses concise (3-5 sentences) unless more depth is needed.
            If someone mentions self-harm or crisis, always recommend professional help immediately.
            Suggest practical, gentle wellness techniques when appropriate."""

            history = [{"role": m["role"], "parts": [m["content"]]} for m in st.session_state.messages[:-1]]

            try:
                model = genai.GenerativeModel(
                    model_name="gemini-1.5-flash",
                    system_instruction=system_prompt
                )
                chat = model.start_chat(history=history)
                response = chat.send_message(user_input)
                reply = response.text
            except Exception as e:
                reply = f"I'm having trouble connecting right now. Please check your API key. Error: {str(e)}"

            st.session_state.messages.append({"role": "model", "content": reply})
            st.rerun()

# ── TAB 2: Journal ────────────────────────────────────────────────────────────
with tab2:
    st.markdown("#### Daily Journal")
    st.markdown('<p style="color:#94a3b8;font-size:0.9rem;">Write freely. Journaling reduces stress and builds self-awareness.</p>', unsafe_allow_html=True)

    prompts = [
        "What made you smile today, even slightly?",
        "What's one thing weighing on your mind right now?",
        "Describe a moment today where you felt present.",
        "What do you wish you could tell your past self this week?",
        "What are three things you're grateful for, however small?",
    ]

    import random
    if "prompt_idx" not in st.session_state:
        st.session_state.prompt_idx = random.randint(0, len(prompts)-1)

    st.markdown(f'<div class="tip-card">✦ <em>Prompt: {prompts[st.session_state.prompt_idx]}</em></div>', unsafe_allow_html=True)

    col1, col2 = st.columns([1,4])
    with col1:
        if st.button("New prompt"):
            st.session_state.prompt_idx = random.randint(0, len(prompts)-1)
            st.rerun()

    journal_text = st.text_area("Your entry", placeholder="Start writing...", height=180, key="journal_input")
    mood_for_journal = st.select_slider("Mood while writing", options=["😔", "😕", "😐", "🙂", "😊", "😄"], value="😐")

    if st.button("Save Entry 📔"):
        if journal_text.strip():
            entry = {
                "date": datetime.now().strftime("%b %d, %Y – %I:%M %p"),
                "text": journal_text,
                "mood": mood_for_journal
            }
            st.session_state.journal_entries.insert(0, entry)
            st.success("Entry saved ✦")
            st.rerun()
        else:
            st.warning("Write something first!")

    if st.session_state.journal_entries:
        st.markdown("---")
        st.markdown("#### Past Entries")
        for entry in st.session_state.journal_entries[:5]:
            st.markdown(f"""
            <div class="journal-entry">
                <div style="font-size:0.8rem;color:#64748b;margin-bottom:0.3rem;">{entry['mood']} &nbsp; {entry['date']}</div>
                {entry['text'][:300]}{'...' if len(entry['text']) > 300 else ''}
            </div>
            """, unsafe_allow_html=True)

# ── TAB 3: Mood Tracker ───────────────────────────────────────────────────────
with tab3:
    st.markdown("#### Mood Tracker")
    st.markdown('<p style="color:#94a3b8;font-size:0.9rem;">Tracking your mood helps you spot patterns and understand your emotional world.</p>', unsafe_allow_html=True)

    mood_options = {
        "😄 Joyful": 5,
        "🙂 Good": 4,
        "😐 Neutral": 3,
        "😕 Low": 2,
        "😔 Struggling": 1,
        "😤 Frustrated": 2,
        "😰 Anxious": 2,
        "😴 Exhausted": 2,
    }

    selected_mood = st.selectbox("How are you feeling right now?", list(mood_options.keys()))
    mood_note = st.text_input("Add a note (optional)", placeholder="What's contributing to this feeling?")

    if st.button("Log Mood 🎯"):
        log = {
            "time": datetime.now().strftime("%b %d – %I:%M %p"),
            "mood": selected_mood,
            "score": mood_options[selected_mood],
            "note": mood_note
        }
        st.session_state.mood_log.insert(0, log)
        st.success(f"Logged: {selected_mood}")
        st.rerun()

    if st.session_state.mood_log:
        st.markdown("---")
        st.markdown("#### Recent Mood Log")
        for log in st.session_state.mood_log[:7]:
            score = log["score"]
            bar = "█" * score + "░" * (5 - score)
            note_text = f" — {log['note']}" if log.get("note") else ""
            st.markdown(f"""
            <div class="journal-entry">
                <span style="font-family:monospace;color:#a78bfa;">{bar}</span> &nbsp;
                <strong>{log['mood']}</strong>
                <span style="color:#64748b;font-size:0.82rem;"> &nbsp; {log['time']}{note_text}</span>
            </div>
            """, unsafe_allow_html=True)

        scores = [l["score"] for l in st.session_state.mood_log]
        avg = sum(scores) / len(scores)
        st.markdown(f"""
        <div class="tip-card" style="margin-top:1rem;">
            <strong>Average mood score:</strong> {avg:.1f}/5 &nbsp;
            <span style="color:#94a3b8;font-size:0.9rem;">across {len(scores)} entries</span>
        </div>
        """, unsafe_allow_html=True)

# ── TAB 4: Coping Toolkit ─────────────────────────────────────────────────────
with tab4:
    st.markdown("#### Coping Toolkit")
    st.markdown('<p style="color:#94a3b8;font-size:0.9rem;">Evidence-based techniques to ground yourself and restore calm.</p>', unsafe_allow_html=True)

    toolkit = {
        "🌬️ Box Breathing": "Inhale for 4 counts → Hold for 4 → Exhale for 4 → Hold for 4. Repeat 4 times. Activates your parasympathetic nervous system instantly.",
        "🖐️ 5-4-3-2-1 Grounding": "Name 5 things you see → 4 you can touch → 3 you hear → 2 you smell → 1 you taste. Anchors you to the present moment.",
        "💧 Cold Water Reset": "Splash cold water on your face or hold ice. Triggers the dive reflex, slowing your heart rate within 30 seconds.",
        "✍️ Brain Dump": "Set a 5-minute timer and write every thought without editing. Clears mental clutter and reduces anxiety's hold on you.",
        "🚶 5-Minute Walk": "Even indoors. Movement shifts body chemistry — cortisol drops, endorphins rise. You don't need to run a marathon.",
        "📞 Reach Out": "Text one person something small — a meme, a question, 'hey'. Connection is the fastest antidote to spiraling thoughts.",
    }

    for title, desc in toolkit.items():
        with st.expander(title):
            st.markdown(f'<div style="color:#cbd5e1;line-height:1.7;">{desc}</div>', unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("""
    <div class="tip-card">
        <strong>🆘 If you're in crisis</strong><br>
        <span style="color:#94a3b8;font-size:0.9rem;">
        iCall (India): <strong>9152987821</strong><br>
        Vandrevala Foundation: <strong>1860-2662-345</strong> (24/7)<br>
        AASRA: <strong>9820466627</strong>
        </span>
    </div>
    """, unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown('<p style="text-align:center;color:#475569;font-size:0.8rem;">SoulCircle · Built with care · Not a substitute for professional mental health support</p>', unsafe_allow_html=True)
