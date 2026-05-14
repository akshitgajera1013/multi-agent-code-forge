import streamlit as st
import subprocess
import sys
import os
import time
from dotenv import load_dotenv

load_dotenv()

# ─── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Multi-Agent AI System",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syne:wght@400;600;800&display=swap');

/* Root theme */
:root {
    --bg:        #0a0c10;
    --surface:   #111318;
    --border:    #1e2230;
    --accent:    #00e5a0;
    --accent2:   #7c6dfa;
    --accent3:   #f7c948;
    --text:      #e8eaf0;
    --muted:     #6b7280;
    --danger:    #ff5370;
    --mono:      'Space Mono', monospace;
    --sans:      'Syne', sans-serif;
}

/* Hide Streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 1.5rem; }

/* Global background */
html, body, [data-testid="stAppViewContainer"] {
    background: var(--bg);
    color: var(--text);
    font-family: var(--sans);
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border);
}
[data-testid="stSidebar"] * { color: var(--text) !important; }

/* Title banner */
.hero-title {
    font-family: var(--sans);
    font-weight: 800;
    font-size: 2.4rem;
    letter-spacing: -0.03em;
    line-height: 1.1;
    background: linear-gradient(135deg, var(--accent) 0%, var(--accent2) 60%, var(--accent3) 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.25rem;
}
.hero-sub {
    font-family: var(--mono);
    font-size: 0.78rem;
    color: var(--muted);
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 1.8rem;
}

/* Agent status cards */
.agent-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 10px;
    margin-bottom: 1.5rem;
}
.agent-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 14px 16px;
    position: relative;
    overflow: hidden;
    transition: border-color 0.3s;
}
.agent-card.active  { border-color: var(--accent);  }
.agent-card.done    { border-color: var(--accent2); }
.agent-card.error   { border-color: var(--danger);  }
.agent-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: var(--border);
    transition: background 0.3s;
}
.agent-card.active::before  { background: var(--accent);  }
.agent-card.done::before    { background: var(--accent2); }
.agent-card.error::before   { background: var(--danger);  }
.agent-icon   { font-size: 1.6rem; margin-bottom: 6px; }
.agent-name   { font-family: var(--sans); font-weight: 600; font-size: 0.85rem; color: var(--text); }
.agent-status { font-family: var(--mono); font-size: 0.68rem; color: var(--muted); margin-top: 3px; }
.agent-card.active  .agent-status { color: var(--accent); }
.agent-card.done    .agent-status { color: var(--accent2);}
.agent-card.error   .agent-status { color: var(--danger); }

/* Log container */
.log-box {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 16px 20px;
    font-family: var(--mono);
    font-size: 0.8rem;
    line-height: 1.7;
    min-height: 160px;
    max-height: 340px;
    overflow-y: auto;
}
.log-planner  { color: #7c6dfa; }
.log-coder    { color: #00e5a0; }
.log-tester   { color: #f7c948; }
.log-lead     { color: #ff8c42; }
.log-system   { color: var(--muted); }
.log-error    { color: var(--danger); }
.log-success  { color: var(--accent); }

/* Result panels */
.result-panel {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    margin-bottom: 14px;
    overflow: hidden;
}
.result-panel-header {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 12px 18px;
    border-bottom: 1px solid var(--border);
    font-family: var(--sans);
    font-weight: 600;
    font-size: 0.85rem;
}
.result-panel-body {
    padding: 16px 18px;
    font-family: var(--mono);
    font-size: 0.78rem;
    line-height: 1.65;
    white-space: pre-wrap;
    word-break: break-word;
    color: var(--text);
}
.badge {
    font-family: var(--mono);
    font-size: 0.65rem;
    padding: 2px 8px;
    border-radius: 20px;
    letter-spacing: 0.08em;
    text-transform: uppercase;
}
.badge-planner { background: #7c6dfa22; color: #7c6dfa; border: 1px solid #7c6dfa55; }
.badge-coder   { background: #00e5a022; color: #00e5a0; border: 1px solid #00e5a055; }
.badge-tester  { background: #f7c94822; color: #f7c948; border: 1px solid #f7c94855; }
.badge-exec    { background: #ff5370222; color: #ff8c42; border: 1px solid #ff8c4255; }
.badge-lead    { background: #ff8c4222; color: #ff8c42; border: 1px solid #ff8c4255; }

/* Inputs */
.stTextArea textarea {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    color: var(--text) !important;
    font-family: var(--mono) !important;
    font-size: 0.85rem !important;
    border-radius: 8px !important;
}
.stTextArea textarea:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 2px #00e5a022 !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, var(--accent), var(--accent2)) !important;
    color: #0a0c10 !important;
    font-family: var(--sans) !important;
    font-weight: 700 !important;
    font-size: 0.9rem !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 0.6rem 1.8rem !important;
    letter-spacing: 0.04em !important;
    transition: opacity 0.2s !important;
    width: 100% !important;
}
.stButton > button:hover { opacity: 0.88 !important; }

/* Select & other inputs */
.stSelectbox > div > div {
    background: var(--surface) !important;
    border-color: var(--border) !important;
    color: var(--text) !important;
}

/* Section label */
.section-label {
    font-family: var(--mono);
    font-size: 0.68rem;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--muted);
    margin-bottom: 8px;
}

/* Spinner tweak */
.stSpinner { color: var(--accent) !important; }

/* Divider */
hr { border-color: var(--border) !important; }

/* Success / error boxes */
.stSuccess, .stError, .stInfo, .stWarning {
    border-radius: 8px !important;
    font-family: var(--mono) !important;
    font-size: 0.82rem !important;
}

/* Exec result block */
.exec-block {
    background: #0d1117;
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 14px 16px;
    font-family: var(--mono);
    font-size: 0.78rem;
    line-height: 1.6;
}
.exec-stdout { color: #00e5a0; }
.exec-stderr { color: #ff5370; }
.exec-rc     { color: var(--muted); }
</style>
""", unsafe_allow_html=True)


# ─── Helpers ──────────────────────────────────────────────────────────────────

def _sanitize_code(code: str) -> str:
    """
    Make generated code safe to run non-interactively:
    - Patch builtins.input so any input() call returns '0' instead of blocking.
    - Suppress interactive __main__ blocks that loop on input().
    """
    import re
    patch = (
        "import builtins as _builtins\n"
        "_builtins.input = lambda *a, **kw: '0'\n"
    )
    if "input(" in code:
        code = re.sub(
            r"if\s+__name__\s*==\s*['\"]{1,3}__main__['\"]{1,3}\s*:",
            "if False:  # suppressed interactive main",
            code,
        )
    return patch + code


def execute_code_direct(code: str, timeout: int = 20) -> dict:
    """
    Run Python code in a subprocess safely.
    Sanitizes interactive input() calls so the process never blocks.
    Returns stdout, stderr, returncode, and a status string.
    """
    safe_code = _sanitize_code(code)
    try:
        result = subprocess.run(
            [sys.executable, "-c", safe_code],
            capture_output=True,
            text=True,
            timeout=timeout,
            stdin=subprocess.DEVNULL,
        )
        return {
            "stdout": result.stdout,
            "stderr": result.stderr,
            "returncode": result.returncode,
            "status": "ok" if result.returncode == 0 else "error",
        }
    except subprocess.TimeoutExpired:
        return {
            "stdout": "",
            "stderr": f"Execution timed out after {timeout}s.",
            "returncode": -1,
            "status": "timeout",
        }


def _get_last_text(result: dict) -> str:
    """Extract the last text message from a langgraph agent result."""
    messages = result.get("messages", [])
    for msg in reversed(messages):
        content = getattr(msg, "content", "")
        if content and isinstance(content, str):
            return content
    return ""


def _make_tools(tavily_key: str):
    """Build shared LangChain tools."""
    from langchain_core.tools import tool

    @tool
    def surf_internet(query: str) -> str:
        """Search the internet for up-to-date information."""
        from langchain_tavily import TavilyClient
        client = TavilyClient(api_key=tavily_key)
        res = client.search(query=query)
        return str(res.results)

    @tool
    def execute_code_tool(code: str) -> str:
        """Execute Python code and return stdout/stderr/returncode."""
        return str(execute_code_direct(code))

    return surf_internet, execute_code_tool


def run_pipeline(problem: str, log_placeholder, card_placeholder):
    """Orchestrate the multi-agent flow with live UI updates."""
    # ── correct modern imports ──────────────────────────────────────────────
    from langgraph.prebuilt import create_react_agent          # LangGraph ≥ 0.1
    from langchain_mistralai.chat_models import ChatMistralAI
    from langchain_core.messages import HumanMessage, SystemMessage

    logs = []

    def append_log(cls, msg):
        logs.append(f'<span class="{cls}">{msg}</span>')
        log_placeholder.markdown(
            f'<div class="log-box">{"<br>".join(logs)}</div>',
            unsafe_allow_html=True,
        )

    def render_cards(states):
        cards_html = '<div class="agent-grid">'
        for name, icon, state, status_text in states:
            css = {"idle": "", "active": "active", "done": "done", "error": "error"}[state]
            cards_html += f"""
            <div class="agent-card {css}">
                <div class="agent-icon">{icon}</div>
                <div class="agent-name">{name}</div>
                <div class="agent-status">{status_text}</div>
            </div>"""
        cards_html += "</div>"
        card_placeholder.markdown(cards_html, unsafe_allow_html=True)

    agents_state = [
        ("Team Lead", "🧑‍💼", "idle", "waiting"),
        ("Planner",   "📋",   "idle", "waiting"),
        ("Coder",     "💻",   "idle", "waiting"),
        ("Tester",    "🧪",   "idle", "waiting"),
    ]
    render_cards(agents_state)

    try:
        mistral_key = os.getenv("MISTRAL_API_KEY", "")
        tavily_key  = os.getenv("TAVILY_API_KEY",  "")
        model = ChatMistralAI(model="mistral-medium-latest", api_key=mistral_key)
        surf_internet, execute_code_tool = _make_tools(tavily_key)

        # ── Planner ──────────────────────────────────────────────────────────
        agents_state[0] = ("Team Lead", "🧑‍💼", "active", "dispatching…")
        agents_state[1] = ("Planner",   "📋",   "active", "planning…")
        render_cards(agents_state)
        append_log("log-system", "▶ Team Lead → Planner: creating plan…")

        planner = create_react_agent(
            model,
            tools=[surf_internet],
            prompt=(
                "You are an experienced software architect. "
                "Break down the given problem into clear, numbered steps. "
                "Do NOT write any code — only the plan."
            ),
        )
        plan_result = planner.invoke({
            "messages": [HumanMessage(content=f"Problem: {problem}")]
        })
        plan = _get_last_text(plan_result)

        agents_state[1] = ("Planner", "📋", "done", "plan ready ✓")
        render_cards(agents_state)
        append_log("log-planner", f"✔ Planner: plan generated ({len(plan.split())} words)")

        # ── Coder ─────────────────────────────────────────────────────────────
        agents_state[2] = ("Coder", "💻", "active", "writing code…")
        render_cards(agents_state)
        append_log("log-system", "▶ Team Lead → Coder: writing code based on plan…")

        coder = create_react_agent(
            model,
            tools=[],
            prompt=(
                "You are an experienced Python developer. "
                "Given a plan, write clean, well-commented Python code with docstrings. "
                "Handle edge cases. Return ONLY the code, no explanations."
            ),
        )
        code_result = coder.invoke({
            "messages": [HumanMessage(content=f"Plan:\n{plan}")]
        })
        code = _get_last_text(code_result)
        # Strip markdown code fences if model wrapped output
        if code.startswith("```"):
            code = "\n".join(
                line for line in code.splitlines()
                if not line.strip().startswith("```")
            ).strip()

        agents_state[2] = ("Coder", "💻", "done", "code ready ✓")
        render_cards(agents_state)
        append_log("log-coder", f"✔ Coder: {len(code.splitlines())} lines of code generated")

        # ── Tester ────────────────────────────────────────────────────────────
        agents_state[3] = ("Tester", "🧪", "active", "writing tests…")
        render_cards(agents_state)
        append_log("log-system", "▶ Team Lead → Tester: generating test cases…")

        tester = create_react_agent(
            model,
            tools=[execute_code_tool],
            prompt=(
                "You are an experienced Python software tester. "
                "Write unittest test cases for the given code. "
                "Return ONLY the test code using Python's unittest framework — no explanations."
            ),
        )
        test_result = tester.invoke({
            "messages": [HumanMessage(content=f"Code to test:\n{code}")]
        })
        tests = _get_last_text(test_result)
        if tests.startswith("```"):
            tests = "\n".join(
                line for line in tests.splitlines()
                if not line.strip().startswith("```")
            ).strip()

        agents_state[3] = ("Tester", "🧪", "done", "tests ready ✓")
        render_cards(agents_state)
        append_log("log-tester", "✔ Tester: test cases generated")

        # ── Execute ───────────────────────────────────────────────────────────
        append_log("log-system", "▶ Team Lead: executing code…")
        exec_result = execute_code_direct(code)

        append_log("log-system", "▶ Team Lead: executing tests…")
        combined = (
            code + "\n\n" + tests
            + "\n\nimport unittest\nunittest.main(argv=[''], exit=False, verbosity=2)"
        )
        test_exec_result = execute_code_direct(combined)

        agents_state[0] = ("Team Lead", "🧑‍💼", "done", "done ✓")
        render_cards(agents_state)
        append_log("log-success", "✔ All agents completed successfully!")

        return {
            "plan": plan,
            "code": code,
            "tests": tests,
            "exec": exec_result,
            "test_exec": test_exec_result,
            "error": None,
        }

    except Exception as e:
        agents_state = [
            (n, i, "error" if st == "active" else st, "error" if st == "active" else s)
            for n, i, st, s in agents_state
        ]
        render_cards(agents_state)
        append_log("log-error", f"✖ Error: {e}")
        return {"error": str(e)}


# ─── Sidebar ──────────────────────────────────────────────────────────────────
# Keys are read from .env / environment silently — never pre-filled in the UI.
# If a key is already in the environment, show a "loaded" indicator only.
_mistral_loaded = bool(os.getenv("MISTRAL_API_KEY"))
_tavily_loaded  = bool(os.getenv("TAVILY_API_KEY"))

with st.sidebar:
    st.markdown('<div class="hero-title" style="font-size:1.4rem;">⚙ Config</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-label">API Keys</div>', unsafe_allow_html=True)

    # Mistral key
    if _mistral_loaded:
        st.markdown(
            '<div style="font-family:var(--mono);font-size:0.75rem;color:#00e5a0;margin-bottom:4px;">'
            '✔ Mistral key loaded from environment</div>',
            unsafe_allow_html=True,
        )
        mistral_key_input = st.text_input(
            "Override Mistral API Key", type="password",
            value="", placeholder="Leave blank to use .env value",
        )
    else:
        mistral_key_input = st.text_input(
            "Mistral API Key", type="password",
            value="", placeholder="sk-…",
        )

    # Tavily key
    if _tavily_loaded:
        st.markdown(
            '<div style="font-family:var(--mono);font-size:0.75rem;color:#00e5a0;margin-bottom:4px;">'
            '✔ Tavily key loaded from environment</div>',
            unsafe_allow_html=True,
        )
        tavily_key_input = st.text_input(
            "Override Tavily API Key", type="password",
            value="", placeholder="Leave blank to use .env value",
        )
    else:
        tavily_key_input = st.text_input(
            "Tavily API Key", type="password",
            value="", placeholder="tvly-…",
        )

    # Only write to env if the user explicitly typed something
    if mistral_key_input.strip():
        os.environ["MISTRAL_API_KEY"] = mistral_key_input.strip()
    if tavily_key_input.strip():
        os.environ["TAVILY_API_KEY"] = tavily_key_input.strip()

    st.divider()
    st.markdown('<div class="section-label">About</div>', unsafe_allow_html=True)
    st.markdown("""
<div style="font-family: var(--mono); font-size: 0.72rem; color: var(--muted); line-height: 1.7;">
🧑‍💼 <b style="color:#ff8c42">Team Lead</b> — orchestrates<br>
📋 <b style="color:#7c6dfa">Planner</b> — breaks down problems<br>
💻 <b style="color:#00e5a0">Coder</b> — writes Python code<br>
🧪 <b style="color:#f7c948">Tester</b> — generates unit tests<br>
</div>
""", unsafe_allow_html=True)

    st.divider()
    st.markdown('<div class="section-label">Example Problems</div>', unsafe_allow_html=True)
    examples = [
        "Write a function to check if a number is prime",
        "Implement a binary search algorithm",
        "Create a function to reverse a linked list",
        "Build a simple calculator with +, -, *, /",
        "Write a function to find duplicates in a list",
    ]
    selected_example = st.selectbox("Load example →", [""] + examples, label_visibility="collapsed")


# ─── Main ─────────────────────────────────────────────────────────────────────
st.markdown('<div class="hero-title">Multi-Agent AI System</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-sub">Planner · Coder · Tester · Team Lead — powered by Mistral</div>', unsafe_allow_html=True)

# Problem input
default_val = selected_example if selected_example else st.session_state.get("last_problem", "")
problem = st.text_area(
    "Problem Statement",
    value=default_val,
    placeholder="Describe a programming problem — e.g. 'Write a function to check if a number is prime'",
    height=110,
    label_visibility="collapsed",
)

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    run_btn = st.button("🚀  Run Multi-Agent Pipeline", use_container_width=True)

st.markdown('<div class="section-label" style="margin-top:1.2rem;">Agent Status</div>', unsafe_allow_html=True)
card_placeholder = st.empty()
card_placeholder.markdown("""
<div class="agent-grid">
  <div class="agent-card"><div class="agent-icon">🧑‍💼</div><div class="agent-name">Team Lead</div><div class="agent-status">idle</div></div>
  <div class="agent-card"><div class="agent-icon">📋</div><div class="agent-name">Planner</div><div class="agent-status">idle</div></div>
  <div class="agent-card"><div class="agent-icon">💻</div><div class="agent-name">Coder</div><div class="agent-status">idle</div></div>
  <div class="agent-card"><div class="agent-icon">🧪</div><div class="agent-name">Tester</div><div class="agent-status">idle</div></div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="section-label">Pipeline Log</div>', unsafe_allow_html=True)
log_placeholder = st.empty()
log_placeholder.markdown('<div class="log-box"><span class="log-system">Awaiting input…</span></div>', unsafe_allow_html=True)

# ── Run ───────────────────────────────────────────────────────────────────────
if run_btn:
    if not problem.strip():
        st.warning("Please enter a problem statement.")
    elif not os.getenv("MISTRAL_API_KEY"):
        st.error("Mistral API key is required. Add it in the sidebar.")
    else:
        st.session_state["last_problem"] = problem
        with st.spinner("Pipeline running…"):
            result = run_pipeline(problem.strip(), log_placeholder, card_placeholder)

        if result.get("error"):
            st.error(f"Pipeline failed: {result['error']}")
        else:
            st.success("Pipeline completed successfully!")
            st.session_state["result"] = result

# ── Results ───────────────────────────────────────────────────────────────────
if "result" in st.session_state and st.session_state["result"].get("error") is None:
    res = st.session_state["result"]
    st.divider()
    st.markdown('<div class="section-label" style="margin-bottom:12px;">Results</div>', unsafe_allow_html=True)

    tab1, tab2, tab3, tab4 = st.tabs(["📋  Plan", "💻  Code", "🧪  Tests", "▶  Execution"])

    with tab1:
        st.markdown(f"""
<div class="result-panel">
  <div class="result-panel-header">
    <span>📋 Planner Output</span>
    <span class="badge badge-planner">Planner Agent</span>
  </div>
  <div class="result-panel-body">{res["plan"]}</div>
</div>""", unsafe_allow_html=True)

    with tab2:
        st.code(res["code"], language="python")
        if st.button("⬇ Download Code"):
            st.download_button("Download code.py", res["code"], file_name="solution.py", mime="text/plain")

    with tab3:
        st.code(res["tests"], language="python")
        if st.button("⬇ Download Tests"):
            st.download_button("Download tests.py", res["tests"], file_name="test_solution.py", mime="text/plain")

    with tab4:
        st.markdown("**Code Execution**")
        exec_r = res["exec"]
        rc_color = "#00e5a0" if exec_r["returncode"] == 0 else "#ff5370"
        st.markdown(f"""
<div class="exec-block">
  <div class="exec-stdout"># stdout\n{exec_r["stdout"] or "(empty)"}</div>
  <div class="exec-stderr"># stderr\n{exec_r["stderr"] or "(none)"}</div>
  <div class="exec-rc"># return code: <span style="color:{rc_color}">{exec_r["returncode"]}</span></div>
</div>""", unsafe_allow_html=True)

        st.markdown("<br>**Test Execution**", unsafe_allow_html=True)
        test_r = res["test_exec"]
        rc_color2 = "#00e5a0" if test_r["returncode"] == 0 else "#ff5370"
        st.markdown(f"""
<div class="exec-block">
  <div class="exec-stdout"># stdout\n{test_r["stdout"] or "(empty)"}</div>
  <div class="exec-stderr"># stderr\n{test_r["stderr"] or "(none)"}</div>
  <div class="exec-rc"># return code: <span style="color:{rc_color2}">{test_r["returncode"]}</span></div>
</div>""", unsafe_allow_html=True)