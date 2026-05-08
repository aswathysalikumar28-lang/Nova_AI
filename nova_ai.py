import streamlit as st
from groq import Groq

st.set_page_config(page_title="Nova AI", page_icon="✦", layout="centered")

API_KEY = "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"

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Syne:wght@700;800&display=swap');

* { font-family: 'Inter', sans-serif; }

/* Background */
[data-testid="stAppViewContainer"] {
    background: #ffffff;
}

/* Sidebar - dark professional */
[data-testid="stSidebar"] {
    background: #0d1117 !important;
    border-right: 1px solid rgba(255,255,255,0.06) !important;
}
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] div,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] code {
    color: #c9d1d9 !important;
    font-family: 'Inter', sans-serif !important;
}
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #e6edf3 !important;
    font-family: 'Syne', sans-serif !important;
}
[data-testid="stSidebar"] .stButton > button {
    background: rgba(33,38,45,0.9) !important;
    color: #c9d1d9 !important;
    border: 1px solid rgba(48,54,61,0.9) !important;
    border-radius: 10px !important;
    font-weight: 500 !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: rgba(48,54,61,0.9) !important;
    color: #e6edf3 !important;
}
[data-testid="stSidebar"] hr {
    border-color: rgba(48,54,61,0.8) !important;
}

/* Chat messages */
[data-testid="stChatMessage"] p {
    color: #111827 !important;
    font-size: 15px !important;
    line-height: 1.75 !important;
    font-family: 'Inter', sans-serif !important;
}
[data-testid="stChatMessage"] li {
    color: #111827 !important;
    font-size: 15px !important;
    line-height: 1.75 !important;
}
[data-testid="stChatMessage"] strong {
    color: #1d4ed8 !important;
    font-weight: 600 !important;
}
[data-testid="stChatMessage"] code {
    background: #eff6ff !important;
    color: #1d4ed8 !important;
    border-radius: 5px !important;
    padding: 2px 7px !important;
    font-size: 13px !important;
}

/* Input */
[data-testid="stChatInput"] textarea {
    color: #111827 !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 15px !important;
}
[data-testid="stChatInput"] textarea::placeholder {
    color: #9ca3af !important;
}

/* Button */
.stButton > button {
    background: #1d4ed8 !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 500 !important;
    font-size: 14px !important;
    padding: 8px 18px !important;
    transition: background 0.2s !important;
}
.stButton > button:hover {
    background: #1e40af !important;
}

/* Divider */
hr { border-color: #e5e7eb !important; }

/* Scrollbar */
::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-thumb { background: #d1d5db; border-radius: 4px; }

/* Title */
h1 { font-family: 'Syne', sans-serif !important; }

/* Block padding */
.block-container { max-width: 760px !important; padding-top: 1.5rem !important; }
</style>
""", unsafe_allow_html=True)

# ── Header ─────────────────────────────────────────────────────────────────
st.markdown("""
<div style='text-align:center; padding: 1rem 0 0.5rem;'>
    <h1 style='font-family:Syne,sans-serif; font-size:2.2rem; font-weight:800;
               background: linear-gradient(90deg, #1d4ed8, #0ea5e9);
               -webkit-background-clip:text; -webkit-text-fill-color:transparent;
               margin-bottom:4px;'>✦ Nova AI</h1>
    <p style='color:#6b7280; font-family:Inter,sans-serif; font-size:13px; margin:0;'>
        Powered by LLaMA 3 &nbsp;·&nbsp; Free &nbsp;·&nbsp; No Quota Issues
    </p>
</div>
""", unsafe_allow_html=True)

st.divider()

# ── Sidebar ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='padding: 8px 0 16px;'>
        <div style='font-family:Syne,sans-serif; font-size:1.2rem; font-weight:800; color:#e6edf3;'>✦ Nova AI</div>
        <div style='font-size:11px; color:rgba(139,148,158,0.6); margin-top:2px;'>Your personal AI assistant</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("⚙️ **Configuration**")
    st.markdown("""
    <div style='background:rgba(22,27,34,0.8); border:1px solid rgba(48,54,61,0.8); border-radius:10px; padding:12px; margin:8px 0;'>
        <div style='font-size:11px; color:rgba(139,148,158,0.7); margin-bottom:4px;'>MODEL</div>
        <div style='font-size:13px; color:#79c0ff;'>llama-3.3-70b-versatile</div>
        <div style='font-size:11px; color:rgba(139,148,158,0.5); margin-top:4px;'>70B parameters · Ultra fast</div>
    </div>
    <div style='background:rgba(22,27,34,0.8); border:1px solid rgba(48,54,61,0.8); border-radius:10px; padding:12px; margin:8px 0;'>
        <div style='font-size:11px; color:rgba(139,148,158,0.7); margin-bottom:4px;'>STATUS</div>
        <div style='display:flex; align-items:center; gap:6px;'>
            <div style='width:7px; height:7px; background:#3fb950; border-radius:50%;'></div>
            <div style='font-size:13px; color:#3fb950;'>Online & Ready</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.divider()
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()
    st.markdown("<div style='font-size:11px; color:rgba(139,148,158,0.3); margin-top:1rem;'>Nova AI · v2.0 · Free Forever</div>", unsafe_allow_html=True)

# ── Session state ───────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

# ── Display messages ────────────────────────────────────────────────────────
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ── Chat input ──────────────────────────────────────────────────────────────
user_input = st.chat_input("Ask Nova anything...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                client = Groq(api_key=API_KEY)
                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[
                        {"role": "system", "content": "You are Nova, a brilliant AI assistant like a smarter Google. Be helpful, clear, and engaging."},
                        *st.session_state.messages
                    ],
                    max_tokens=1024,
                    temperature=0.7,
                )
                reply = response.choices[0].message.content
                st.markdown(reply)
                st.session_state.messages.append({"role": "assistant", "content": reply})

            except Exception as e:
                st.error(f"❌ Error: {str(e)}")