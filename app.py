

import html as _html
import inspect

import streamlit as st
import streamlit.components.v1 as components

# ----------------------------------------------------------------------------
# PAGE CONFIG
# ----------------------------------------------------------------------------
st.set_page_config(
    page_title="PlacementPrep AI",
    page_icon="P",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ----------------------------------------------------------------------------
# VERSION COMPATIBILITY (works on older and newer Streamlit releases)
# ----------------------------------------------------------------------------
STRETCH = (
    {"width": "stretch"}
    if "width" in inspect.signature(st.button).parameters
    else {"use_container_width": True}
)
CODE_KW = {"wrap_lines": True} if "wrap_lines" in inspect.signature(st.code).parameters else {}

# ----------------------------------------------------------------------------
# CONSTANTS
# ----------------------------------------------------------------------------
PAGES = ["Dashboard", "Practice Hub", "Career Roadmap", "AI Mentor", "Profile"]

ROLES = [
    "Software Development Engineer",
    "Data Analyst",
    "Data Scientist",
    "Full Stack Developer",
    "Backend Developer",
    "Frontend Developer",
    "DevOps Engineer",
    "Machine Learning Engineer",
    "Cloud Engineer",
    "QA / Test Engineer",
]

SKILLS = [
    "Data Structures & Algorithms",
    "Python",
    "Java",
    "C++",
    "SQL & DBMS",
    "Operating Systems",
    "Computer Networks",
    "Object-Oriented Programming",
    "System Design Basics",
    "Web Development",
    "Machine Learning",
    "Cloud & DevOps",
    "Aptitude & Reasoning",
    "Communication Skills",
]

PRACTICE_TYPES = {
    "Technical Interview": "core technical concepts and problem-solving discussions",
    "Coding & DSA": "coding problems and data structures & algorithms",
    "HR Interview": "behavioural and HR questions",
    "Project Deep-Dive": "questions about my projects, design decisions and trade-offs",
    "Aptitude": "quantitative, logical reasoning and verbal aptitude",
}

DIFFICULTIES = ["Beginner", "Intermediate", "Advanced"]
DURATIONS = [4, 6, 8, 12]

# ----------------------------------------------------------------------------
# IBM WATSONX ORCHESTRATE EMBED SNIPPET
# ----------------------------------------------------------------------------
# >>> IBM-PROVIDED DEPLOYMENT SNIPPET (replace here if IBM gives you a new one) <<<
IBM_EMBED_SNIPPET = """
<script>
  window.wxOConfiguration = {
    orchestrationID: "20261210-0935-1527-9089-117b23620c6a_20261210-0935-1657-0080-14d05058b716",
    hostURL: "https://ap-south-1.dl.watson-orchestrate.ibm.com",
    rootElementID: "root",
    chatOptions: {
        agentId: "df3677a5-f4ee-427f-8130-a050f014dee3",
        agentEnvironmentId: "0701c3f4-41e9-4b1d-85c9-a5a064807b0f",
    }
  };
  setTimeout(function () {
    const script = document.createElement('script');
    script.src = `${window.wxOConfiguration.hostURL}/wxochat/wxoLoader.js?embed=true`;
    script.addEventListener('load', function () {
        wxoLoader.init();
    });
    document.head.appendChild(script);
  }, 0);
</script>
"""
# >>> END OF IBM-PROVIDED SNIPPET <<<

# ----------------------------------------------------------------------------
# STYLING
# ----------------------------------------------------------------------------
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

:root {
    --primary: #4F46E5;
    --primary-dark: #3730A3;
    --soft: #EEF2FF;
    --bg: #F8FAFC;
    --surface: #FFFFFF;
    --text: #0F172A;
    --body: #334155;
    --muted: #64748B;
    --border: #E2E8F0;
    --border-strong: #CBD5E1;
    --font: 'Inter', 'Segoe UI', system-ui, -apple-system, 'Helvetica Neue', Arial, sans-serif;
    --mono: 'JetBrains Mono', 'SFMono-Regular', Consolas, 'Courier New', monospace;
    color-scheme: light;
}

/* ---------- Base ---------- */
html, body, .stApp { background: var(--bg) !important; color: var(--text); color-scheme: light; }

/* Font: applied to containers and text elements (NOT to icon spans, so Streamlit icons keep working) */
html, body, .stApp,
.stApp p, .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5, .stApp h6,
.stApp label, .stApp li, .stApp a, .stApp input, .stApp textarea, .stApp button,
.stApp [data-baseweb], .stApp [data-testid="stMarkdownContainer"],
.stApp [data-testid="stWidgetLabel"], .stApp [data-testid="stCaptionContainer"],
.stApp .chip, .stApp .brand, .stApp .brand span {
    font-family: var(--font) !important;
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
}
.stApp code, .stApp pre, .stApp [data-testid="stCode"] * { font-family: var(--mono) !important; }

[data-testid="stHeader"] { background: transparent !important; }
[data-testid="stToolbar"], [data-testid="stDecoration"], #MainMenu, footer { display: none !important; }
.block-container { padding-top: 3rem; padding-bottom: 3rem; max-width: 1180px; }

[data-testid="stMarkdownContainer"] p, [data-testid="stMarkdownContainer"] li { color: var(--body); line-height: 1.6; }
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p { color: var(--muted) !important; }
h1, h2, h3, h4 { color: var(--text); letter-spacing: -0.02em; }
hr { border-color: var(--border) !important; }

/* ---------- Widget labels ---------- */
[data-testid="stWidgetLabel"], [data-testid="stWidgetLabel"] p, [data-testid="stWidgetLabel"] label {
    color: var(--body) !important; font-size: 0.85rem !important; font-weight: 600 !important;
}

/* ---------- Sidebar ---------- */
section[data-testid="stSidebar"] { background: var(--surface) !important; border-right: 1px solid var(--border); }
section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color: var(--text); }
.brand { font-size: 1.3rem; font-weight: 700; color: var(--text); letter-spacing: -0.03em; }
.brand span { color: var(--primary); }
.brand-tag { font-size: 0.78rem; color: var(--muted); margin: 0.2rem 0 1.4rem; }

/* Sidebar navigation (buttons styled as a menu) */
section[data-testid="stSidebar"] .stButton { margin-bottom: -0.35rem; }
section[data-testid="stSidebar"] .stButton button {
    justify-content: flex-start; border-radius: 10px; padding: 0.5rem 0.85rem; box-shadow: none;
}
section[data-testid="stSidebar"] .stButton button div { justify-content: flex-start; }
section[data-testid="stSidebar"] .stButton button p { color: inherit !important; font-weight: 500; font-size: 0.93rem; text-align: left; }
section[data-testid="stSidebar"] button[kind="secondary"],
section[data-testid="stSidebar"] [data-testid="stBaseButton-secondary"] {
    background: transparent !important; border: 1px solid transparent !important; color: var(--body) !important;
}
section[data-testid="stSidebar"] button[kind="secondary"]:hover,
section[data-testid="stSidebar"] [data-testid="stBaseButton-secondary"]:hover {
    background: #F1F5F9 !important; color: var(--text) !important;
}
section[data-testid="stSidebar"] button[kind="primary"],
section[data-testid="stSidebar"] [data-testid="stBaseButton-primary"] {
    background: var(--soft) !important; border: 1px solid transparent !important; color: var(--primary-dark) !important;
}
section[data-testid="stSidebar"] button[kind="primary"] p,
section[data-testid="stSidebar"] [data-testid="stBaseButton-primary"] p { font-weight: 600; }

.side-user { background: #F8FAFC; border: 1px solid var(--border); border-radius: 12px; padding: 0.8rem 0.95rem; margin-bottom: 0.7rem; }
.side-user .who { font-weight: 600; color: var(--text); font-size: 0.92rem; }
.side-user .role { color: var(--muted); font-size: 0.8rem; margin-top: 0.1rem; }

/* ---------- Page headers ---------- */
.page-title { font-size: 1.75rem; font-weight: 700; color: var(--text); letter-spacing: -0.03em; margin-bottom: 0.25rem; }
.page-sub { color: var(--muted); margin-bottom: 1.6rem; font-size: 0.97rem; line-height: 1.55; }
.section-title {
    font-size: 0.74rem; font-weight: 600; color: var(--muted);
    text-transform: uppercase; letter-spacing: 0.09em; margin: 1.9rem 0 0.8rem;
}

/* ---------- Cards ---------- */
.card {
    background: var(--surface); border: 1px solid var(--border); border-radius: 14px;
    padding: 1.2rem 1.3rem; height: 100%; box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04);
    transition: border-color 0.15s ease, box-shadow 0.15s ease;
}
.card:hover { border-color: var(--border-strong); box-shadow: 0 4px 12px rgba(15, 23, 42, 0.06); }
.card h4 { margin: 0 0 0.4rem; font-size: 0.98rem; color: var(--text); font-weight: 600; }
.card p { margin: 0; color: var(--muted) !important; font-size: 0.88rem; line-height: 1.6; }

.stApp .hero {
    background: linear-gradient(135deg, #1E1B4B 0%, #3730A3 55%, #4F46E5 100%);
    border-radius: 16px; padding: 2.1rem 2.3rem; margin-bottom: 1.4rem;
}
.stApp .hero h1 { color: #FFFFFF; font-size: 1.7rem; font-weight: 700; margin: 0 0 0.45rem; letter-spacing: -0.03em; }
.stApp .hero p { color: #C7D2FE !important; margin: 0; font-size: 0.97rem; line-height: 1.6; max-width: 640px; }

.metric { background: var(--surface); border: 1px solid var(--border); border-radius: 14px; padding: 1rem 1.2rem; box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04); }
.metric .label { font-size: 0.7rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.08em; font-weight: 600; }
.metric .value { font-size: 1.75rem; font-weight: 700; color: var(--text); margin-top: 0.25rem; letter-spacing: -0.03em; }

.chip {
    display: inline-block; background: var(--soft); color: var(--primary-dark); border-radius: 999px;
    padding: 0.2rem 0.75rem; font-size: 0.78rem; font-weight: 500; margin: 0.15rem 0.25rem 0.15rem 0;
}
.kv { color: var(--muted); font-size: 0.78rem; font-weight: 500; margin-bottom: 0.1rem; }
.kv-val { color: var(--text); font-weight: 600; margin-bottom: 0.85rem; }

.note {
    background: var(--soft); border: 1px solid #C7D2FE; border-radius: 12px;
    padding: 0.85rem 1.1rem; color: var(--primary-dark); font-size: 0.9rem; margin-bottom: 1rem; line-height: 1.55;
}

/* ---------- Buttons ---------- */
.stButton > button, .stFormSubmitButton > button {
    border-radius: 10px; font-weight: 600; padding: 0.5rem 1.1rem; transition: all 0.15s ease;
}

/* ---------- Inputs (fallback in case the theme file is missing) ---------- */
div[data-baseweb="input"], div[data-baseweb="base-input"], div[data-baseweb="textarea"] {
    background: #FFFFFF !important; border-radius: 10px !important;
}
div[data-baseweb="input"], div[data-baseweb="textarea"] { border: 1px solid var(--border-strong) !important; }
div[data-baseweb="input"]:focus-within, div[data-baseweb="textarea"]:focus-within,
div[data-baseweb="select"] > div:focus-within {
    border-color: var(--primary) !important; box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.15) !important;
}
.stTextInput input, .stTextArea textarea, .stNumberInput input {
    background: transparent !important; color: var(--text) !important; -webkit-text-fill-color: var(--text);
}
.stTextInput input::placeholder, .stTextArea textarea::placeholder {
    color: #94A3B8 !important; -webkit-text-fill-color: #94A3B8; opacity: 1;
}
[data-testid="stNumberInput"] button { background: #F1F5F9 !important; color: var(--body) !important; border: none !important; }
[data-testid="stNumberInput"] button svg { fill: var(--body) !important; color: var(--body) !important; }

div[data-baseweb="select"] > div {
    background: #FFFFFF !important; border: 1px solid var(--border-strong) !important; border-radius: 10px !important;
}
div[data-baseweb="select"] div, div[data-baseweb="select"] input { color: var(--text) !important; -webkit-text-fill-color: var(--text); }
div[data-baseweb="select"] svg { fill: var(--muted) !important; color: var(--muted) !important; }
span[data-baseweb="tag"] { background: var(--soft) !important; border-radius: 8px !important; }
span[data-baseweb="tag"] * { color: var(--primary-dark) !important; fill: var(--primary-dark) !important; }
div[data-baseweb="popover"] > div, div[data-baseweb="popover"] ul, div[data-baseweb="menu"] {
    background: #FFFFFF !important; border-radius: 10px;
}
div[data-baseweb="popover"] li { background: #FFFFFF !important; color: var(--text) !important; }
div[data-baseweb="popover"] li:hover, div[data-baseweb="popover"] li[aria-selected="true"] { background: var(--soft) !important; }
div[data-baseweb="popover"] li * { color: var(--text) !important; }

/* ---------- Checkbox, expanders, forms, progress, code ---------- */
label[data-baseweb="checkbox"] p, [data-testid="stCheckbox"] p { color: var(--body) !important; font-size: 0.93rem; }
div[data-testid="stExpander"] { background: var(--surface); border: 1px solid var(--border) !important; border-radius: 12px; }
div[data-testid="stExpander"] details, div[data-testid="stExpander"] summary { background: transparent !important; }
div[data-testid="stExpander"] summary p { color: var(--text) !important; font-weight: 600; }
div[data-testid="stExpander"] summary svg { color: var(--muted) !important; fill: var(--muted) !important; }
div[data-testid="stForm"] {
    background: var(--surface); border: 1px solid var(--border) !important; border-radius: 14px; padding: 1.3rem 1.4rem;
    box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04);
}
[data-testid="stProgress"] p { color: var(--muted) !important; font-size: 0.82rem; }
[data-testid="stProgress"] div[role="progressbar"] { background: #E2E8F0 !important; border-radius: 999px; }
[data-testid="stProgress"] div[role="progressbar"] > div { background: var(--primary) !important; border-radius: 999px; }
[data-testid="stCode"], [data-testid="stCode"] pre {
    background: #F8FAFC !important; border: 1px solid var(--border); border-radius: 12px;
}
[data-testid="stCode"] code, [data-testid="stCode"] span { color: var(--body) !important; font-size: 0.84rem; line-height: 1.7; }

@media (max-width: 768px) {
    .block-container { padding-left: 1rem; padding-right: 1rem; padding-top: 2.5rem; }
    .stApp .hero { padding: 1.4rem; }
    .page-title { font-size: 1.45rem; }
}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)


# ----------------------------------------------------------------------------
# SMALL UTILITIES
# ----------------------------------------------------------------------------
def clean(value) -> str:
    """Safely convert any value (including None) to a stripped string."""
    return "" if value is None else str(value).strip()


def esc(value) -> str:
    """HTML-escape user-provided text before placing it inside raw HTML."""
    return _html.escape(clean(value), quote=True)


# ----------------------------------------------------------------------------
# SESSION STATE
# ----------------------------------------------------------------------------
def init_state():
    defaults = {
        "page": "Dashboard",
        "profile": {"name": "", "role": ROLES[0], "skills": [], "goals": ""},
        "profile_saved": False,
        "roadmap": None,           # dict with role, weeks, plan
        "done_tasks": set(),       # task ids completed
        "prompt_history": [],      # generated practice prompts
        "last_prompt": "",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


init_state()


# ----------------------------------------------------------------------------
# HELPERS
# ----------------------------------------------------------------------------
def go_to(page_name: str):
    """Callback used by buttons to switch pages."""
    st.session_state.page = page_name


def profile_completeness() -> int:
    p = st.session_state.profile
    checks = [bool(clean(p.get("name"))), bool(p["role"]), bool(p["skills"]), bool(clean(p.get("goals")))]
    return int(sum(checks) / len(checks) * 100)


def roadmap_task_ids():
    rm = st.session_state.roadmap
    if not rm:
        return []
    return [t["id"] for week in rm["plan"] for t in week["tasks"]]


def roadmap_progress() -> int:
    ids = roadmap_task_ids()
    if not ids:
        return 0
    done = len([i for i in ids if i in st.session_state.done_tasks])
    return int(done / len(ids) * 100)


def sync_task(task_id: str):
    """Checkbox callback: make the completed set match the checkbox's actual value."""
    if st.session_state.get(f"chk_{task_id}"):
        st.session_state.done_tasks.add(task_id)
    else:
        st.session_state.done_tasks.discard(task_id)


def reset_task_state():
    """Clear completed tasks AND the stored checkbox widget values (prevents stale ticks)."""
    st.session_state.done_tasks = set()
    for key in [k for k in st.session_state.keys() if str(k).startswith("chk_")]:
        del st.session_state[key]


def metric_card(label: str, value: str):
    st.markdown(
        f'<div class="metric"><div class="label">{esc(label)}</div><div class="value">{esc(value)}</div></div>',
        unsafe_allow_html=True,
    )


def info_card(title: str, body: str):
    st.markdown(f'<div class="card"><h4>{esc(title)}</h4><p>{esc(body)}</p></div>', unsafe_allow_html=True)


def page_header(title: str, subtitle: str):
    st.markdown(
        f'<div class="page-title">{esc(title)}</div><div class="page-sub">{esc(subtitle)}</div>',
        unsafe_allow_html=True,
    )


# ----------------------------------------------------------------------------
# BUSINESS LOGIC
# ----------------------------------------------------------------------------
def build_practice_prompt(category, difficulty, topic, count, role, name):
    """Create a customised prompt the student can paste into any AI assistant."""
    focus = PRACTICE_TYPES[category]
    intro = f"My name is {name} and I am" if name else "I am"
    lines = [
        f"You are an experienced interviewer conducting a {category.lower()} round for the role of {role}.",
        f"{intro} a candidate preparing for campus placements.",
        "",
        f"Focus area: {focus}.",
        f"Topic: {topic}.",
        f"Difficulty level: {difficulty}.",
        f"Number of questions: {count}.",
        "",
        "Instructions:",
        "1. Ask me exactly one question at a time and wait for my answer.",
        "2. After each answer, give a score out of 10, point out what was good, what was missing, and a model answer.",
        "3. Increase or decrease the difficulty based on how well I perform.",
    ]
    if category == "Coding & DSA":
        lines.append("4. For coding questions, discuss time and space complexity and ask me to optimise my approach.")
    elif category == "Project Deep-Dive":
        lines.append("4. Ask follow-ups about architecture, challenges faced, testing, and what I would improve.")
    elif category == "HR Interview":
        lines.append("4. Encourage structured answers using the STAR method (Situation, Task, Action, Result).")
    elif category == "Aptitude":
        lines.append("4. Include a short worked solution and a faster shortcut method for each question.")
    else:
        lines.append("4. Ask follow-up questions that test depth of understanding, not just definitions.")
    lines += ["", "At the end, give a summary of my strengths, weak areas, and a 3-step improvement plan."]
    return "\n".join(lines)


def build_roadmap(role, weeks, skills):
    """Generate a weekly roadmap: learning weeks, a practice/revision block, then a final mock-interview week."""
    plan = []
    skill_weeks = max(weeks - max(1, weeks // 4) - 1, 1)  # weeks reserved for learning skills
    buckets = [[] for _ in range(skill_weeks)]
    for i, s in enumerate(skills):
        buckets[i % skill_weeks].append(s)

    for w in range(1, weeks + 1):
        if w <= skill_weeks:
            focus_skills = buckets[w - 1] or ["Core fundamentals"]
            title = "Learn: " + ", ".join(focus_skills)
            tasks = []
            for s in focus_skills:
                tasks.append(f"Study the key concepts of {s} and make concise notes")
                tasks.append(f"Solve 8-10 practice problems or exercises on {s}")
            tasks.append("Revisit mistakes from the week and note recurring weak points")
        elif w < weeks:
            title = "Practice and revision"
            tasks = [
                f"Attempt 2 timed coding/aptitude sets relevant to {role}",
                "Revise your notes and re-solve 10 problems you got wrong earlier",
                "Practise 5 HR questions using the STAR method",
                "Prepare a 2-minute walkthrough of each of your projects",
            ]
        else:
            title = "Mock interviews and final polish"
            tasks = [
                "Take 2 full-length mock technical interviews",
                "Take 1 mock HR interview and record your answers for review",
                "Update your resume and verify every project and skill listed",
                f"Research target companies hiring for {role} and prepare tailored answers",
                "Revise key formulas, patterns and cheat-sheets",
            ]
        plan.append({
            "week": w,
            "title": title,
            "tasks": [{"id": f"w{w}_t{i}", "text": t} for i, t in enumerate(tasks)],
        })
    return {"role": role, "weeks": weeks, "skills": skills, "plan": plan}


# ----------------------------------------------------------------------------
# SIDEBAR
# ----------------------------------------------------------------------------
def render_sidebar():
    with st.sidebar:
        st.markdown(
            '<div class="brand">Placement<span>Prep</span> AI</div>'
            '<div class="brand-tag">Prepare Smarter. Get Placement-Ready.</div>',
            unsafe_allow_html=True,
        )
        for page in PAGES:
            st.button(
                page,
                key=f"nav_{page}",
                on_click=go_to,
                args=(page,),
                type="primary" if st.session_state.page == page else "secondary",
                **STRETCH,
            )

        st.divider()
        name = clean(st.session_state.profile.get("name"))
        st.markdown(
            f'<div class="side-user"><div class="who">{esc(name) if name else "Guest student"}</div>'
            f'<div class="role">{esc(st.session_state.profile["role"])}</div></div>',
            unsafe_allow_html=True,
        )
        st.progress(profile_completeness() / 100, text=f"Profile {profile_completeness()}% complete")


# ----------------------------------------------------------------------------
# PAGE: DASHBOARD
# ----------------------------------------------------------------------------
def page_dashboard():
    p = st.session_state.profile
    name = clean(p.get("name"))
    greeting = f"Welcome back, {esc(name)}" if name else "Welcome to PlacementPrep AI"
    st.markdown(
        f'<div class="hero"><h1>{greeting}</h1>'
        "<p>Track your preparation, practise interviews and follow a structured roadmap "
        "built around your target role.</p></div>",
        unsafe_allow_html=True,
    )

    left, right = st.columns([1.2, 1], gap="large")
    with left:
        st.markdown('<div class="section-title" style="margin-top:0">Student profile</div>', unsafe_allow_html=True)
        skills_html = "".join(f'<span class="chip">{esc(s)}</span>' for s in p["skills"]) or '<span class="kv">No skills added yet</span>'
        st.markdown(
            f"""<div class="card">
            <div class="kv">Name</div><div class="kv-val">{esc(name) or "Not set"}</div>
            <div class="kv">Target role</div><div class="kv-val">{esc(p["role"])}</div>
            <div class="kv">Skills</div><div>{skills_html}</div>
            </div>""",
            unsafe_allow_html=True,
        )
        st.write("")
        st.button("Edit profile", key="dash_edit_profile", on_click=go_to, args=("Profile",))
    with right:
        st.markdown('<div class="section-title" style="margin-top:0">Target job role</div>', unsafe_allow_html=True)
        with st.container(border=True):
            new_role = st.selectbox(
                "Select your target role",
                ROLES,
                index=ROLES.index(p["role"]) if p["role"] in ROLES else 0,
                key="dash_role",
            )
            if new_role != p["role"]:
                st.session_state.profile["role"] = new_role
                st.rerun()
            st.caption("Your practice prompts and roadmap default to this role.")

    st.markdown('<div class="section-title">Preparation overview</div>', unsafe_allow_html=True)
    rm = st.session_state.roadmap
    ids = roadmap_task_ids()
    done = len([i for i in ids if i in st.session_state.done_tasks])
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        metric_card("Profile completion", f"{profile_completeness()}%")
    with c2:
        metric_card("Roadmap progress", f"{roadmap_progress()}%")
    with c3:
        metric_card("Tasks completed", f"{done}/{len(ids)}" if ids else "0")
    with c4:
        metric_card("Practice sets created", str(len(st.session_state.prompt_history)))

    if rm:
        st.write("")
        st.progress(roadmap_progress() / 100, text=f"{rm['weeks']}-week roadmap for {rm['role']}")

    st.markdown('<div class="section-title">Preparation workspace</div>', unsafe_allow_html=True)
    cards = [
        ("Practice Hub", "Generate customised interview prompts for technical, DSA, HR, project and aptitude rounds."),
        ("Career Roadmap", "Build a week-by-week study plan for your target role and track tasks as you finish them."),
        ("AI Mentor", "Chat with the IBM watsonx Orchestrate mentor for guidance and doubt clearing."),
        ("Profile", "Keep your skills, role and goals up to date for better recommendations."),
    ]
    cols = st.columns(4, gap="medium")
    for col, (title, body) in zip(cols, cards):
        with col:
            info_card(title, body)
            st.write("")
            st.button("Open", key=f"open_{title}", on_click=go_to, args=(title,), **STRETCH)


# ----------------------------------------------------------------------------
# PAGE: PRACTICE HUB
# ----------------------------------------------------------------------------
def page_practice():
    page_header("Practice Hub", "Create a customised AI interview prompt and paste it into your preferred AI assistant.")
    p = st.session_state.profile

    left, right = st.columns([1, 1.15], gap="large")
    with left:
        with st.form("practice_form"):
            category = st.selectbox("Practice type", list(PRACTICE_TYPES.keys()))
            if hasattr(st, "segmented_control"):
                difficulty = st.segmented_control("Difficulty", DIFFICULTIES, default="Intermediate") or "Intermediate"
            else:
                difficulty = st.radio("Difficulty", DIFFICULTIES, index=1, horizontal=True)
            topic = st.text_input("Topic", placeholder="e.g. Binary trees, SQL joins, Leadership, Probability")
            count = st.number_input("Number of questions", min_value=1, max_value=50, value=5, step=1)
            role = st.selectbox(
                "Target role",
                ROLES,
                index=ROLES.index(p["role"]) if p["role"] in ROLES else 0,
            )
            submitted = st.form_submit_button("Generate prompt", type="primary", **STRETCH)

        if submitted:
            if not clean(topic):
                st.error("Please enter a topic before generating a prompt.")
            else:
                prompt = build_practice_prompt(category, difficulty, clean(topic), int(count), role, clean(p.get("name")))
                st.session_state.last_prompt = prompt
                st.session_state.prompt_history.append(
                    {"category": category, "topic": clean(topic), "difficulty": difficulty, "prompt": prompt}
                )
                st.success("Prompt generated.")

    with right:
        st.markdown('<div class="section-title" style="margin-top:0">Your customised prompt</div>', unsafe_allow_html=True)
        if st.session_state.last_prompt:
            st.code(st.session_state.last_prompt, language="text", **CODE_KW)
            st.caption("Use the copy icon at the top-right of the box, then paste the prompt into an AI assistant.")
        else:
            info_card("No prompt yet", "Fill in the form and select Generate prompt. Your prompt will appear here.")

    if st.session_state.prompt_history:
        st.markdown('<div class="section-title">Recent prompts</div>', unsafe_allow_html=True)
        for item in reversed(st.session_state.prompt_history[-5:]):
            with st.expander(f"{item['category']} - {item['topic']} ({item['difficulty']})"):
                st.code(item["prompt"], language="text", **CODE_KW)
        if st.button("Clear history"):
            st.session_state.prompt_history = []
            st.session_state.last_prompt = ""
            st.rerun()


# ----------------------------------------------------------------------------
# PAGE: CAREER ROADMAP
# ----------------------------------------------------------------------------
def page_roadmap():
    page_header("Career Roadmap", "Generate a weekly plan tailored to your role, timeline and skills.")
    p = st.session_state.profile

    with st.form("roadmap_form"):
        c1, c2 = st.columns(2)
        with c1:
            role = st.selectbox("Target role", ROLES, index=ROLES.index(p["role"]) if p["role"] in ROLES else 0)
        with c2:
            weeks = st.selectbox("Preparation duration (weeks)", DURATIONS, index=1)
        skills = st.multiselect(
            "Skills to learn",
            SKILLS,
            default=[s for s in p["skills"] if s in SKILLS],
        )
        submitted = st.form_submit_button("Generate roadmap", type="primary")

    if submitted:
        if not skills:
            st.error("Select at least one skill to generate a roadmap.")
        else:
            st.session_state.roadmap = build_roadmap(role, int(weeks), skills)
            reset_task_state()
            st.success("Roadmap generated.")

    rm = st.session_state.roadmap
    if not rm:
        st.write("")
        info_card("No roadmap yet", "Choose a role, duration and skills above, then select Generate roadmap.")
        return

    st.markdown(
        f'<div class="section-title">{rm["weeks"]}-week plan for {esc(rm["role"])}</div>',
        unsafe_allow_html=True,
    )
    st.progress(roadmap_progress() / 100, text=f"{roadmap_progress()}% complete")
    st.write("")

    for week in rm["plan"]:
        week_done = len([t for t in week["tasks"] if t["id"] in st.session_state.done_tasks])
        label = f"Week {week['week']}: {week['title']}  ({week_done}/{len(week['tasks'])} done)"
        with st.expander(label, expanded=(week["week"] == 1)):
            for task in week["tasks"]:
                st.checkbox(
                    task["text"],
                    value=task["id"] in st.session_state.done_tasks,
                    key=f"chk_{task['id']}",
                    on_change=sync_task,
                    args=(task["id"],),
                )

    st.write("")
    if st.button("Reset roadmap"):
        st.session_state.roadmap = None
        reset_task_state()
        st.rerun()


# ----------------------------------------------------------------------------
# PAGE: AI MENTOR (IBM watsonx Orchestrate)
# ----------------------------------------------------------------------------
def page_mentor():
    page_header("AI Mentor", "Your dedicated IBM watsonx Orchestrate mentor for interview guidance and doubt clearing.")

    snippet = clean(IBM_EMBED_SNIPPET)
    if not snippet:
        info_card(
            "Chat not configured",
            "Paste your IBM watsonx Orchestrate embed code into IBM_EMBED_SNIPPET to enable the AI Mentor.",
        )
        return

    st.markdown(
        '<div class="note">Ask about interview preparation, resume feedback, concept doubts or how to '
        "structure your study plan. For mock interviews, generate a prompt in the Practice Hub first.</div>",
        unsafe_allow_html=True,
    )

    # The snippet expects an element with id="root" to mount the chat into.
    page_html = f"""
    <html>
      <body style="margin:0;font-family:Inter,'Segoe UI',sans-serif;background:#FFFFFF;">
        <div id="root" style="width:100%;height:100vh;"></div>
        {snippet}
      </body>
    </html>
    """
    try:
        if hasattr(st, "iframe"):          # newer Streamlit versions
            st.iframe(page_html, height=720)
        else:                              # older Streamlit versions
            components.html(page_html, height=720, scrolling=False)
    except Exception as exc:  # pragma: no cover
        st.error(f"Could not load the AI Mentor: {exc}")

    st.caption("If the chat does not appear, check your internet connection and that this domain is allowed in your IBM Orchestrate channel settings.")


# ----------------------------------------------------------------------------
# PAGE: PROFILE
# ----------------------------------------------------------------------------
def page_profile():
    page_header("Profile", "Keep your details current so recommendations stay relevant.")
    p = st.session_state.profile

    with st.form("profile_form"):
        name = st.text_input("Student name", value=p["name"], placeholder="Your full name")
        role = st.selectbox("Target role", ROLES, index=ROLES.index(p["role"]) if p["role"] in ROLES else 0)
        skills = st.multiselect("Skills", SKILLS, default=[s for s in p["skills"] if s in SKILLS])
        goals = st.text_area(
            "Preparation goals",
            value=p["goals"],
            placeholder="e.g. Crack a product-company interview within 3 months and improve my DSA speed.",
            height=120,
        )
        saved = st.form_submit_button("Save profile", type="primary")

    if saved:
        if not clean(name):
            st.error("Please enter your name.")
        else:
            st.session_state.profile = {
                "name": clean(name),
                "role": role,
                "skills": skills,
                "goals": clean(goals),
            }
            st.session_state.profile_saved = True
            st.rerun()

    if st.session_state.profile_saved:
        st.success("Your profile is saved for this session.")

    if st.button("Clear profile"):
        st.session_state.profile = {"name": "", "role": ROLES[0], "skills": [], "goals": ""}
        st.session_state.profile_saved = False
        st.rerun()


# ----------------------------------------------------------------------------
# ROUTER
# ----------------------------------------------------------------------------
render_sidebar()

ROUTES = {
    "Dashboard": page_dashboard,
    "Practice Hub": page_practice,
    "Career Roadmap": page_roadmap,
    "AI Mentor": page_mentor,
    "Profile": page_profile,
}
ROUTES[st.session_state.page]()