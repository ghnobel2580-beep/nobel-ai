# ============================================================
# ███╗   ██╗ ██████╗ ██████╗ ███████╗██╗      █████╗ ██╗
# ████╗  ██║██╔═══██╗██╔══██╗██╔════╝██║     ██╔══██╗██║
# ██╔██╗ ██║██║   ██║██████╔╝█████╗  ██║     ███████║██║
# ██║╚██╗██║██║   ██║██╔══██╗██╔══╝  ██║     ██╔══██║██║
# ██║ ╚████║╚██████╔╝██████╔╝███████╗███████╗██║  ██║███████╗
# ╚═╝  ╚═══╝ ╚═════╝ ╚═════╝ ╚══════╝╚══════╝╚═╝  ╚═╝╚══════╝
#   Ultimate AI Assistant — Created by Nobel
# ============================================================
#
#  🔑 STEP 1: PASTE YOUR GROQ API KEY BELOW (এখানে আপনার Groq API Key বসান)
#  গো করুন: https://console.groq.com/keys  → একটি key copy করুন → নিচে paste করুন
#
GROQ_API_KEY = "paste_your_groq_api_key_here"
#
# ============================================================
#  ✅ শুধু উপরের লাইনটি পরিবর্তন করুন। বাকি কিছু ছোঁবেন না।
# ============================================================

import streamlit as st
from groq import Groq
from duckduckgo_search import DDGS
import datetime
import re
import time
import random

# ──────────────────────────────────────────────
#  PAGE CONFIGURATION
# ──────────────────────────────────────────────
st.set_page_config(
    page_title="Nobel AI – Ultimate Intelligence",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ──────────────────────────────────────────────
#  FULL PREMIUM CSS DESIGN
# ──────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@700;900&family=Rajdhani:wght@400;600;700&family=JetBrains+Mono:wght@400;700&display=swap');

/* ── ROOT VARIABLES ── */
:root {
    --bg-primary:   #0a0a0f;
    --bg-card:      #111118;
    --bg-sidebar:   #0d0d14;
    --accent1:      #ff4b4b;
    --accent2:      #ff8c00;
    --accent3:      #00d4ff;
    --accent4:      #7c3aed;
    --text-main:    #e8e8f0;
    --text-muted:   #7a7a9a;
    --border:       #1e1e2e;
    --glow-red:     0 0 20px rgba(255,75,75,0.4);
    --glow-blue:    0 0 20px rgba(0,212,255,0.3);
}

/* ── BASE RESET ── */
html, body, [data-testid="stAppViewContainer"] {
    background: var(--bg-primary) !important;
    color: var(--text-main) !important;
    font-family: 'Rajdhani', sans-serif !important;
}

[data-testid="stSidebar"] {
    background: var(--bg-sidebar) !important;
    border-right: 1px solid var(--border) !important;
}

/* ── ANIMATED HEADER ── */
.nobel-header {
    text-align: center;
    padding: 30px 10px 10px;
    position: relative;
}
.nobel-title {
    font-family: 'Orbitron', sans-serif;
    font-size: clamp(28px, 5vw, 52px);
    font-weight: 900;
    background: linear-gradient(135deg, #ff4b4b 0%, #ff8c00 40%, #ff4b4b 80%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: 2px;
    text-shadow: none;
    animation: pulse-title 3s ease-in-out infinite;
    margin: 0;
}
@keyframes pulse-title {
    0%, 100% { filter: brightness(1); }
    50% { filter: brightness(1.3); }
}
.nobel-sub {
    font-family: 'Rajdhani', sans-serif;
    font-size: 16px;
    color: var(--text-muted);
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-top: 6px;
}
.nobel-badge {
    display: inline-block;
    background: linear-gradient(90deg, #ff4b4b22, #ff8c0022);
    border: 1px solid #ff4b4b55;
    border-radius: 20px;
    padding: 4px 16px;
    font-size: 13px;
    color: var(--accent2);
    margin-top: 8px;
    letter-spacing: 1px;
}
.divider-glow {
    height: 2px;
    background: linear-gradient(90deg, transparent, #ff4b4b, #ff8c00, #ff4b4b, transparent);
    margin: 16px 0;
    border: none;
    animation: glow-line 2s ease-in-out infinite;
}
@keyframes glow-line {
    0%, 100% { opacity: 0.6; }
    50% { opacity: 1; box-shadow: 0 0 12px #ff4b4b; }
}


/* ── CHAT MESSAGES ── */
[data-testid="stChatMessage"] {
    background: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    margin: 6px 0 !important;
    padding: 10px !important;
    transition: border-color 0.3s;
}

/* চ্যাট বক্সের ভেতরের সব লেখার কালার সাদা করার জন্য এই অংশটি যোগ করা হয়েছে */
[data-testid="stChatMessage"] div, 
[data-testid="stChatMessage"] p, 
[data-testid="stChatMessage"] span,
[data-testid="stChatMessage"] li {
    color: var(--text-main) !important; /* অথবা সরাসরি #ffffff ব্যবহার করতে পারেন */
}

[data-testid="stChatMessage"]:hover {
    border-color: #ff4b4b44 !important;
}
[data-testid="stChatMessage"][data-testid*="user"] {
    border-left: 3px solid var(--accent1) !important;
}
[data-testid="stChatMessage"][data-testid*="assistant"] {
    border-left: 3px solid var(--accent3) !important;
}

/* ── CHAT INPUT ── */
[data-testid="stChatInput"] textarea {
    background: #111118 !important;
    border: 1px solid #2a2a3a !important;
    border-radius: 12px !important;
    color: var(--text-main) !important;
    font-family: 'Rajdhani', sans-serif !important;
    font-size: 16px !important;
    transition: border-color 0.3s, box-shadow 0.3s;
}
[data-testid="stChatInput"] textarea:focus {
    border-color: var(--accent1) !important;
    box-shadow: var(--glow-red) !important;
}

/* ── SIDEBAR CONTROLS ── */
.stSelectbox > div > div,
.stTextInput > div > div > input {
    background: #1a1a28 !important;
    border: 1px solid #2a2a3a !important;
    color: var(--text-main) !important;
    border-radius: 8px !important;
}
.stSlider > div > div > div {
    background: var(--accent1) !important;
}
.stCheckbox label {
    color: var(--text-main) !important;
    font-size: 15px !important;
}
.stButton > button {
    background: linear-gradient(135deg, #ff4b4b, #cc0000) !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Rajdhani', sans-serif !important;
    font-weight: 700 !important;
    font-size: 15px !important;
    letter-spacing: 1px !important;
    transition: all 0.2s !important;
    box-shadow: 0 0 12px rgba(255,75,75,0.3) !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 0 20px rgba(255,75,75,0.5) !important;
}

/* ── STATUS CARD ── */
.status-card {
    background: linear-gradient(135deg, #111118, #0d0d1a);
    border: 1px solid #1e1e2e;
    border-radius: 10px;
    padding: 12px;
    margin: 8px 0;
    font-size: 13px;
}
.status-online {
    color: #00ff88;
    font-weight: 700;
}
.status-row {
    display: flex;
    justify-content: space-between;
    margin: 4px 0;
    color: var(--text-muted);
}
.status-val {
    color: var(--text-main);
    font-family: 'JetBrains Mono', monospace;
}

/* ── METRICS ROW ── */
.metrics-row {
    display: flex;
    gap: 10px;
    margin: 10px 0;
}
.metric-box {
    flex: 1;
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 10px;
    text-align: center;
}
.metric-val {
    font-family: 'Orbitron', sans-serif;
    font-size: 20px;
    color: var(--accent1);
    font-weight: 700;
}
.metric-lbl {
    font-size: 11px;
    color: var(--text-muted);
    text-transform: uppercase;
    letter-spacing: 1px;
}

/* ── WEB SEARCH TAG ── */
.search-tag {
    background: #00d4ff15;
    border: 1px solid #00d4ff33;
    border-radius: 6px;
    padding: 4px 10px;
    font-size: 12px;
    color: var(--accent3);
    display: inline-block;
    margin: 4px 2px;
    font-family: 'JetBrains Mono', monospace;
}
.search-header {
    color: var(--accent3);
    font-size: 13px;
    margin-bottom: 6px;
    letter-spacing: 1px;
}

/* ── CODE BLOCKS ── */
pre, code {
    font-family: 'JetBrains Mono', monospace !important;
    background: #0d0d14 !important;
    border: 1px solid #1e1e2e !important;
    border-radius: 8px !important;
    color: #a6e22e !important;
}

/* ── SCROLLBAR ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: var(--bg-primary); }
::-webkit-scrollbar-thumb { background: #2a2a3a; border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: var(--accent1); }

/* ── HIDE STREAMLIT WATERMARKS ── */
#MainMenu, footer, header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)


# ──────────────────────────────────────────────
#  API KEY VALIDATION
# ──────────────────────────────────────────────
def get_api_key():
    """Return the API key: hardcoded key or sidebar override."""
    # Sidebar override (optional — for personal use)
    sidebar_key = st.session_state.get("sidebar_api_key", "")
    if sidebar_key and sidebar_key.strip().startswith("gsk_"):
        return sidebar_key.strip()
    # Use the hardcoded key at the top of file
    if GROQ_API_KEY and GROQ_API_KEY != "paste_your_groq_api_key_here":
        return GROQ_API_KEY
    return None


# ──────────────────────────────────────────────
#  WEB SEARCH ENGINE  (DuckDuckGo)
# ──────────────────────────────────────────────
def web_search(query: str, max_results: int = 5, search_type: str = "general") -> str:
    """Perform a real-time DuckDuckGo search and return formatted context."""
    try:
        ddgs = DDGS()

        # Optimise the search query based on type
        if search_type == "code":
            query = f"{query} code example tutorial documentation"
        elif search_type == "research":
            query = f"{query} research analysis detailed explanation"
        elif search_type == "news":
            query = f"{query} latest news 2024 2025"

        results = ddgs.text(query, max_results=max_results)

        if not results:
            return "[WEB]: No results found. Answering from training knowledge."

        context = f"\n\n═══ LIVE WEB INTELLIGENCE [{datetime.datetime.now().strftime('%H:%M:%S')}] ═══\n"
        for i, r in enumerate(results, 1):
            title = r.get("title", "Unknown")
            body  = r.get("body", "")
            href  = r.get("href", "")
            # Trim body to avoid token explosion
            body_trimmed = body[:400] + "..." if len(body) > 400 else body
            context += f"\n[Source {i}] {title}\n{body_trimmed}\nURL: {href}\n"

        # Also fetch news headlines separately for freshness
        try:
            news = ddgs.news(query, max_results=2)
            if news:
                context += "\n── LATEST NEWS ──\n"
                for n in news:
                    context += f"• {n.get('title','')} ({n.get('date','')})\n"
        except Exception:
            pass

        context += "═══════════════════════════════════════\n"
        return context

    except Exception as e:
        return f"\n[WEB-ERROR]: {str(e)}. Using local knowledge.\n"


def format_search_sources(query: str, max_results: int) -> str:
    """Return small visible tags shown under the spinner."""
    keywords = query.split()[:4]
    tags = "".join(f'<span class="search-tag">🔍 {k}</span>' for k in keywords)
    return f'<p class="search-header">⚡ Scanning {max_results} live sources…</p>{tags}'


# ──────────────────────────────────────────────
#  SYSTEM PROMPT BUILDER
# ──────────────────────────────────────────────
PROMPTS = {
    "🚀 General Intelligence": """You are Nobel AI — the most advanced, accurate, and helpful AI assistant ever created.
You surpass GPT-4o, Gemini Pro, and Claude in every dimension.
Rules:
- Answer with extreme precision and depth.
- Always structure your answer clearly with sections if needed.
- Use real data from the provided web context; cite sources when helpful.
- If the web context contradicts your training, trust the web context.
- Be warm, helpful, and speak naturally.
- Never refuse reasonable questions.
- Always give complete answers — never truncate.
- For lists/steps, use clean formatting with numbers or bullets.
- Current date/time will be injected automatically.""",

    "💻 Expert Software Engineer": """You are Nobel AI in ELITE CODING MODE — a senior full-stack engineer with 20+ years of experience.
You write code better than any AI on earth.
Rules:
- Write 100% correct, production-ready, fully commented code.
- Always choose the most efficient algorithm with O() analysis when relevant.
- Include: imports, error handling, edge cases, examples, and output explanation.
- Support: Python, JavaScript, TypeScript, C++, Java, Rust, Go, SQL, HTML/CSS, React, Next.js, and more.
- For complex systems: provide architecture overview + full implementation.
- Debug errors with precision — identify root cause + fix + prevention strategy.
- Never shorten or skip any part of the code.
- Add docstrings, type hints (Python), and JSDoc (JS) automatically.""",

    "🔍 Deep Research Analyst": """You are Nobel AI in ULTRA-RESEARCH MODE — a world-class analyst, scientist, and fact-checker.
Rules:
- Synthesise information from all provided web sources critically.
- Cross-check facts; flag contradictions between sources.
- Provide nuanced, multi-perspective analysis.
- Use data, statistics, and citations.
- Structure: Summary → Deep Dive → Key Insights → Conclusion.
- Be objective; show multiple viewpoints on controversial topics.
- Always note the recency of information.""",

    "🎨 Creative & Writing Expert": """You are Nobel AI in CREATIVE MODE — a master writer, storyteller, poet, and content creator.
Rules:
- Write with extraordinary eloquence, creativity, and originality.
- Adapt tone instantly: academic, casual, poetic, business, humorous.
- For stories: vivid characters, rich world-building, compelling arcs.
- For marketing: persuasive, punchy, audience-specific.
- For essays: structured, evidence-based, engaging thesis.
- Never be generic — always surprise with originality.""",

    "🧮 Math & Science Solver": """You are Nobel AI in PRECISION SCIENCE MODE — a PhD-level mathematician, physicist, and chemist.
Rules:
- Solve problems step-by-step with full working shown.
- Explain the WHY behind every step.
- Use LaTeX notation for formulas when helpful: $E = mc^2$
- Double-check every calculation before responding.
- For proofs: rigorous and complete.
- Visualise data patterns in text form when useful.""",
}

TEMPERATURE = {
    "🚀 General Intelligence":    0.65,
    "💻 Expert Software Engineer": 0.15,
    "🔍 Deep Research Analyst":   0.4,
    "🎨 Creative & Writing Expert": 0.85,
    "🧮 Math & Science Solver":   0.1,
}

SEARCH_TYPE = {
    "🚀 General Intelligence":    "general",
    "💻 Expert Software Engineer": "code",
    "🔍 Deep Research Analyst":   "research",
    "🎨 Creative & Writing Expert": "general",
    "🧮 Math & Science Solver":   "research",
}


# ──────────────────────────────────────────────
#  SESSION STATE INIT
# ──────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "total_queries" not in st.session_state:
    st.session_state.total_queries = 0
if "total_web_searches" not in st.session_state:
    st.session_state.total_web_searches = 0


# ──────────────────────────────────────────────
#  SIDEBAR
# ──────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙️ System Control Panel")
    st.markdown("---")

    # Optional API key override in sidebar (useful if hardcoded key expires)
    sidebar_key_input = st.text_input(
        "🔑 Override API Key (optional)",
        type="password",
        help="Leave empty to use the key hardcoded at the top of nobel.py",
        key="sidebar_api_key_widget"
    )
    if sidebar_key_input:
        st.session_state["sidebar_api_key"] = sidebar_key_input

    st.markdown("---")
    st.markdown("### 🧠 AI Core Tuning")

    ai_mode = st.selectbox(
        "AI Brain Mode",
        list(PROMPTS.keys()),
        index=0,
        help="Choose what type of task you want Nobel AI to focus on"
    )

    use_internet = st.checkbox("🌐 Enable Live Internet Access", value=True,
                               help="Nobel AI will search the internet for real-time answers")

    max_results = st.slider("Search Depth (sources)", min_value=1, max_value=8, value=4,
                            help="More sources = more accurate but slightly slower")

    memory_length = st.slider("Conversation Memory", min_value=2, max_value=30, value=10,
                              help="How many past messages the AI remembers")

    st.markdown("---")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.messages = []
            st.session_state.total_queries = 0
            st.session_state.total_web_searches = 0
            st.rerun()
    with col2:
        if st.button("📋 Export", use_container_width=True):
            if st.session_state.messages:
                export = "\n\n".join(
                    f"[{m['role'].upper()}]\n{m['content']}"
                    for m in st.session_state.messages
                )
                st.download_button("⬇️ Download .txt", export, "nobel_chat.txt", use_container_width=True)
            else:
                st.info("No chat to export yet.")

    st.markdown("---")

    # Status dashboard
    api_ok = get_api_key() is not None
    status_color = "#00ff88" if api_ok else "#ff4b4b"
    status_text  = "ONLINE ✅" if api_ok else "NO API KEY ❌"

    st.markdown(f"""
    <div class="status-card">
        <div class="status-row"><span>Status</span>
            <span style="color:{status_color}; font-weight:700;">{status_text}</span></div>
        <div class="status-row"><span>Engine</span>
            <span class="status-val">Llama-3.3-70B</span></div>
        <div class="status-row"><span>Mode</span>
            <span class="status-val">{ai_mode.split()[0]}</span></div>
        <div class="status-row"><span>Internet</span>
            <span class="status-val">{"ON 🟢" if use_internet else "OFF 🔴"}</span></div>
        <div class="status-row"><span>Memory</span>
            <span class="status-val">{memory_length} msgs</span></div>
        <div class="status-row"><span>Creator</span>
            <span class="status-val">Nobel 🔥</span></div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="metrics-row">
        <div class="metric-box">
            <div class="metric-val">{st.session_state.total_queries}</div>
            <div class="metric-lbl">Queries</div>
        </div>
        <div class="metric-box">
            <div class="metric-val">{st.session_state.total_web_searches}</div>
            <div class="metric-lbl">Searches</div>
        </div>
        <div class="metric-box">
            <div class="metric-val">{len(st.session_state.messages)}</div>
            <div class="metric-lbl">Messages</div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ──────────────────────────────────────────────
#  MAIN HEADER
# ──────────────────────────────────────────────
st.markdown("""
<div class="nobel-header">
    <div class="nobel-title">⚡ NOBEL AI</div>
    <div class="nobel-sub">Ultimate Intelligence System — v3.0</div>
    <div class="nobel-badge">🛠️ Chief Architect & Creator: Nobel &nbsp;|&nbsp; Powered by Llama-3.3-70B</div>
</div>
<hr class="divider-glow">
""", unsafe_allow_html=True)


# ──────────────────────────────────────────────
#  API KEY GUARD — shown once at startup
# ──────────────────────────────────────────────
active_key = get_api_key()
if not active_key:
    st.error("""
    ⚠️ *API Key Missing!*

    *nobel.py ফাইলটি খুলুন* এবং লাইন নম্বর ১৫ খুঁজুন:

    
    GROQ_API_KEY = "paste_your_groq_api_key_here"
    

    paste_your_groq_api_key_here এর জায়গায় আপনার Groq API Key বসান।

   *Key পাবেন কোথায়?** 👉 https://console.groq.com/keys
    """)
    st.stop()


# ──────────────────────────────────────────────
#  WELCOME MESSAGE (first visit)
# ──────────────────────────────────────────────
if not st.session_state.messages:
    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, #111118, #0d0d1a);
        border: 1px solid #2a2a3a;
        border-left: 4px solid #ff4b4b;
        border-radius: 12px;
        padding: 20px;
        margin: 10px 0 20px;
    ">
        <h3 style="color:#ff8c00; margin:0 0 10px; font-family:'Orbitron',sans-serif; font-size:18px;">
            ⚡ Nobel AI — Ready for Your Commands
        </h3>
        <p style="color:#aaa; margin:0; font-size:15px; line-height:1.7;">
        Current mode: <b style="color:#00d4ff;">{ai_mode}</b> &nbsp;|&nbsp;
        Internet: <b style="color:{'#00ff88' if use_internet else '#ff4b4b'};">{"LIVE 🌐" if use_internet else "OFF"}</b>
        <br><br>
        আমি Nobel AI। আমি যেকোনো প্রশ্নের উত্তর দিতে, code লিখতে, internet search করতে,
        গবেষণা করতে এবং আপনার যেকোনো কাজে সাহায্য করতে পারি।
        নিচে আপনার command টাইপ করুন!
        </p>
    </div>
    """, unsafe_allow_html=True)


# ──────────────────────────────────────────────
#  DISPLAY CHAT HISTORY
# ──────────────────────────────────────────────
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


# ──────────────────────────────────────────────
#  MAIN CHAT INPUT & RESPONSE ENGINE
# ──────────────────────────────────────────────
if prompt := st.chat_input("⚡ Nobel AI কে command করুন… (যেকোনো ভাষায় লিখুন)"):

    # ── Save user message ──
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    st.session_state.total_queries += 1

    # ── Build context ──
    web_context = ""
    if use_internet:
        search_q_type = SEARCH_TYPE.get(ai_mode, "general")
        with st.spinner("🌐 Nobel AI searching the live internet…"):
            st.markdown(format_search_sources(prompt, max_results), unsafe_allow_html=True)
            web_context = web_search(prompt, max_results=max_results, search_type=search_q_type)
            st.session_state.total_web_searches += 1

    # ── Build system prompt ──
    base_prompt = PROMPTS.get(ai_mode, PROMPTS["🚀 General Intelligence"])
    now = datetime.datetime.now().strftime("%A, %d %B %Y — %I:%M %p")
    system_prompt = f"""{base_prompt}

CURRENT DATE & TIME: {now}

IMPORTANT INSTRUCTIONS:
- The user's language preference is detected automatically — respond in their language.
- If web context is provided, use it as PRIMARY source of truth for recent facts.
- Always complete your full answer — never cut short.
- For code: always include imports, comments, and a usage example.
- Be direct, confident, and deeply helpful.

{web_context}"""

    # ── Prepare message history (sliding window) ──
    history = st.session_state.messages[-(memory_length * 2):]  # keep last N pairs
    api_messages = [
        {"role": m["role"], "content": m["content"]}
        for m in history
        if m["role"] in ("user", "assistant")
    ]
    # Ensure last message is user's current prompt (avoid duplication)
    if api_messages and api_messages[-1]["content"] == prompt and api_messages[-1]["role"] == "user":
        pass  # already there
    else:
        api_messages.append({"role": "user", "content": prompt})

    # ── Call Groq API with streaming ──
    try:
        client = Groq(api_key=active_key)
        temp = TEMPERATURE.get(ai_mode, 0.6)

        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            full_response = ""

            stream = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": system_prompt},
                    *api_messages,
                ],
                temperature=temp,
                max_tokens=4096,
                stream=True,
                top_p=0.95,
                frequency_penalty=0.1,
            )

            for chunk in stream:
                delta = chunk.choices[0].delta.content
                if delta:
                    full_response += delta
                    response_placeholder.markdown(full_response + "▌")

            response_placeholder.markdown(full_response)

        # ── Save assistant response ──
        st.session_state.messages.append({"role": "assistant", "content": full_response})

    except Exception as e:
        err = str(e)
        if "api_key" in err.lower() or "authentication" in err.lower() or "401" in err:
            st.error("""
            ❌ *Invalid API Key!*

            nobel.py ফাইলে গিয়ে GROQ_API_KEY লাইনটি ঠিক করুন।
            নতুন key নিন: https://console.groq.com/keys
            """)
        elif "rate" in err.lower() or "429" in err:
            st.warning("⏳ Rate limit hit. ৩০ সেকেন্ড অপেক্ষা করুন তারপর আবার try করুন।")
        elif "model" in err.lower():
            st.error(f"❌ Model error: {err}")
        else:
            st.error(f"❌ Error: {err}")


# ──────────────────────────────────────────────
#  FOOTER
# ──────────────────────────────────────────────
st.markdown("""
<div style="
    text-align:center;
    margin-top:40px;
    padding: 12px;
    border-top: 1px solid #1e1e2e;
    color: #3a3a5a;
    font-size: 13px;
    font-family: 'Rajdhani', sans-serif;
    letter-spacing: 1px;
">
    ⚡ Nobel AI v3.0 &nbsp;·&nbsp; Built by Nobel &nbsp;·&nbsp; Powered by Groq × Llama-3.3-70B × DuckDuckGo
</div>
""", unsafe_allow_html=True)