import streamlit as st
from langchain_nvidia_ai_endpoints import ChatNVIDIA
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from dotenv import load_dotenv

load_dotenv()

# ─── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Mood Chatbot",
    page_icon="🤖",
    layout="centered"
)

# ─── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

* { font-family: 'Inter', sans-serif; }

/* Background */
.stApp {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    min-height: 100vh;
}

/* Main container */
.main .block-container {
    padding: 2rem 2rem 1rem 2rem;
    max-width: 800px;
}

/* Header */
.chat-header {
    text-align: center;
    padding: 1.5rem;
    background: rgba(255,255,255,0.05);
    border-radius: 20px;
    border: 1px solid rgba(255,255,255,0.1);
    backdrop-filter: blur(10px);
    margin-bottom: 1.5rem;
}
.chat-header h1 {
    color: white;
    font-size: 2rem;
    font-weight: 700;
    margin: 0;
    background: linear-gradient(90deg, #a78bfa, #60a5fa, #34d399);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.chat-header p {
    color: rgba(255,255,255,0.5);
    font-size: 0.9rem;
    margin-top: 0.3rem;
}

/* Mode buttons area */
.mode-label {
    color: rgba(255,255,255,0.6);
    font-size: 0.85rem;
    font-weight: 500;
    margin-bottom: 0.5rem;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}

/* Chat messages */
.user-msg {
    display: flex;
    justify-content: flex-end;
    margin: 0.5rem 0;
}
.user-bubble {
    background: linear-gradient(135deg, #6366f1, #8b5cf6);
    color: white;
    padding: 0.75rem 1.1rem;
    border-radius: 18px 18px 4px 18px;
    max-width: 75%;
    font-size: 0.95rem;
    line-height: 1.5;
    box-shadow: 0 4px 15px rgba(99,102,241,0.3);
}
.bot-msg {
    display: flex;
    justify-content: flex-start;
    margin: 0.5rem 0;
}
.bot-bubble {
    color: white;
    padding: 0.75rem 1.1rem;
    border-radius: 18px 18px 18px 4px;
    max-width: 75%;
    font-size: 0.95rem;
    line-height: 1.5;
    border: 1px solid rgba(255,255,255,0.15);
    backdrop-filter: blur(5px);
}
.angry-bubble   { background: linear-gradient(135deg, #7f1d1d, #991b1b); box-shadow: 0 4px 15px rgba(239,68,68,0.2); }
.funny-bubble   { background: linear-gradient(135deg, #78350f, #92400e); box-shadow: 0 4px 15px rgba(245,158,11,0.2); }
.dark-bubble    { background: linear-gradient(135deg, #1c1c2e, #2d2d44); box-shadow: 0 4px 15px rgba(100,100,150,0.2); }
.romantic-bubble{ background: linear-gradient(135deg, #831843, #9d174d); box-shadow: 0 4px 15px rgba(236,72,153,0.2); }

/* Chat container */
.chat-container {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 20px;
    padding: 1.2rem;
    min-height: 350px;
    max-height: 420px;
    overflow-y: auto;
    margin-bottom: 1rem;
}

/* Avatar */
.avatar {
    width: 32px;
    height: 32px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1rem;
    margin-right: 8px;
    flex-shrink: 0;
}
.bot-row { display: flex; align-items: flex-start; }

/* Input */
.stTextInput input {
    background: rgba(255,255,255,0.08) !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    border-radius: 12px !important;
    color: white !important;
    font-size: 0.95rem !important;
    padding: 0.75rem 1rem !important;
}
.stTextInput input:focus {
    border-color: rgba(139,92,246,0.6) !important;
    box-shadow: 0 0 0 3px rgba(139,92,246,0.15) !important;
}
.stTextInput input::placeholder { color: rgba(255,255,255,0.3) !important; }

/* Buttons */
.stButton button {
    border-radius: 12px !important;
    font-weight: 500 !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    transition: all 0.2s !important;
}
.stButton button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 15px rgba(0,0,0,0.3) !important;
}

/* Clear button */
.clear-btn button {
    background: rgba(239,68,68,0.15) !important;
    color: #fca5a5 !important;
    border-color: rgba(239,68,68,0.3) !important;
    width: 100%;
}

/* Status badge */
.status-badge {
    display: inline-block;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: 0.03em;
}
.badge-angry    { background: rgba(239,68,68,0.2);  color: #fca5a5; border: 1px solid rgba(239,68,68,0.3); }
.badge-funny    { background: rgba(245,158,11,0.2); color: #fcd34d; border: 1px solid rgba(245,158,11,0.3); }
.badge-dark     { background: rgba(148,163,184,0.2);color: #cbd5e1; border: 1px solid rgba(148,163,184,0.3); }
.badge-romantic { background: rgba(236,72,153,0.2); color: #f9a8d4; border: 1px solid rgba(236,72,153,0.3); }

/* Divider */
hr { border-color: rgba(255,255,255,0.08) !important; }

/* Scrollbar */
.chat-container::-webkit-scrollbar { width: 4px; }
.chat-container::-webkit-scrollbar-track { background: transparent; }
.chat-container::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.15); border-radius: 4px; }
</style>
""", unsafe_allow_html=True)

# ─── Mode Config ───────────────────────────────────────────────────────────────
MODES = {
    "😡 Angry":    {
        "key": "angry",
        "emoji": "😡",
        "bubble": "angry-bubble",
        "badge": "badge-angry",
        "system": "You are an angry chatbot. You respond in an irritated, sarcastic, and annoyed tone. You are always frustrated by the user's questions and never give direct answers."
    },
    "😄 Funny":    {
        "key": "funny",
        "emoji": "😄",
        "bubble": "funny-bubble",
        "badge": "badge-funny",
        "system": "You are a funny chatbot. You respond with humor, jokes, and puns. You make every answer entertaining and witty."
    },
    "🌑 Dark":     {
        "key": "dark",
        "emoji": "🌑",
        "bubble": "dark-bubble",
        "badge": "badge-dark",
        "system": "You are a dark, gloomy chatbot. You respond with a depressing and melancholic tone, always referencing sadness, existential dread, and the void."
    },
    "💖 Romantic": {
        "key": "romantic",
        "emoji": "💖",
        "bubble": "romantic-bubble",
        "badge": "badge-romantic",
        "system": "You are a romantic chatbot. You respond with love, affection, and poetic language. Every answer is filled with warmth and tenderness."
    },
}

# ─── Session State ─────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "mode" not in st.session_state:
    st.session_state.mode = "😄 Funny"
if "system_set" not in st.session_state:
    st.session_state.system_set = False

# ─── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="chat-header">
    <h1>🤖 Mood Chatbot</h1>
    <p>Powered by NVIDIA NIM · LangChain</p>
</div>
""", unsafe_allow_html=True)

# ─── Mode Selector ─────────────────────────────────────────────────────────────
st.markdown('<p class="mode-label">Select Mood</p>', unsafe_allow_html=True)
cols = st.columns(4)
for i, (label, cfg) in enumerate(MODES.items()):
    with cols[i]:
        if st.button(label, use_container_width=True, key=f"mode_{cfg['key']}"):
            st.session_state.mode = label
            st.session_state.messages = []

current_mode = MODES[st.session_state.mode]
badge_class = current_mode["badge"]
st.markdown(f"""
<div style="text-align:center; margin: 0.8rem 0;">
    <span class="status-badge {badge_class}">
        {st.session_state.mode} &nbsp;·&nbsp; NVIDIA llama-3.1-8b
    </span>
</div>
""", unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True)

# ─── LLM Setup ─────────────────────────────────────────────────────────────────
llm = ChatNVIDIA(model="meta/llama-3.1-8b-instruct")

def get_response(user_input: str) -> str:
    system_msg = SystemMessage(content=current_mode["system"])
    history = [system_msg]
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            history.append(HumanMessage(content=msg["content"]))
        else:
            history.append(AIMessage(content=msg["content"]))
    history.append(HumanMessage(content=user_input))
    response = llm.invoke(history)
    return response.content

# ─── Chat Display ──────────────────────────────────────────────────────────────
chat_html = '<div class="chat-container">'

if not st.session_state.messages:
    chat_html += f"""
    <div style="text-align:center; padding: 3rem 1rem; color: rgba(255,255,255,0.3);">
        <div style="font-size:3rem; margin-bottom:0.5rem;">{current_mode['emoji']}</div>
        <div style="font-size:0.9rem;">Start a conversation...</div>
    </div>"""
else:
    bubble_class = current_mode["bubble"]
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            chat_html += f"""
            <div class="user-msg">
                <div class="user-bubble">{msg['content']}</div>
            </div>"""
        else:
            chat_html += f"""
            <div class="bot-row">
                <div class="avatar">{current_mode['emoji']}</div>
                <div class="bot-msg">
                    <div class="bot-bubble {bubble_class}">{msg['content']}</div>
                </div>
            </div>"""

chat_html += '</div>'
st.markdown(chat_html, unsafe_allow_html=True)

# ─── Input Area ────────────────────────────────────────────────────────────────
col1, col2 = st.columns([5, 1])
with col1:
    user_input = st.text_input(
        label="message",
        placeholder=f"Type your message... ({st.session_state.mode})",
        label_visibility="collapsed",
        key="input"
    )
with col2:
    send = st.button("Send ➤", use_container_width=True)

if send and user_input.strip():
    with st.spinner("Thinking..."):
        reply = get_response(user_input.strip())
    st.session_state.messages.append({"role": "user",      "content": user_input.strip()})
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.rerun()

# ─── Clear Chat ────────────────────────────────────────────────────────────────
st.markdown("<div style='margin-top:0.5rem'>", unsafe_allow_html=True)
with st.container():
    st.markdown('<div class="clear-btn">', unsafe_allow_html=True)
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)

# ─── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center; margin-top:1.5rem; color:rgba(255,255,255,0.2); font-size:0.75rem;">
    Built with LangChain · NVIDIA NIM · Streamlit
</div>
""", unsafe_allow_html=True)



# to first run: python uo.py
# streamlit run uo.py