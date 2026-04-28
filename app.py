import streamlit as st
from utils.data_loader import load_csv, get_data_summary
from utils.agent import build_agent, ask_agent


def inject_styles() -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=IBM+Plex+Mono:wght@400;500&display=swap');

        :root {
            --sf-bg: #09090b;
            --sf-surface: #111113;
            --sf-card: #18181b;
            --sf-border-subtle: rgba(255, 255, 255, 0.06);
            --sf-border: rgba(255, 255, 255, 0.10);
            --sf-text: #fafafa;
            --sf-muted: #a1a1aa;
            --sf-accent: #ffffff;
            --sf-accent-hover: #e4e4e7;
            --sf-accent-glow: rgba(255, 255, 255, 0.15);
            --sf-accent-2: #3b82f6;
            --sf-success: #4ade80;
            --sf-danger: #fb7185;
            --sf-shadow: 0 16px 38px rgba(0, 0, 0, 0.45);
            --sf-radius-lg: 16px;
            --sf-radius-md: 12px;
        }

        .stApp {
            font-family: 'Plus Jakarta Sans', sans-serif;
            color: var(--sf-text);
            background:
                radial-gradient(circle at 82% -2%, rgba(255, 255, 255, 0.09), transparent 34%),
                radial-gradient(circle at -5% 22%, rgba(59, 130, 246, 0.14), transparent 32%),
                linear-gradient(180deg, #09090b 0%, #09090b 100%);
        }

        .block-container {
            max-width: 1200px;
            padding-top: 2rem;
            padding-bottom: 2rem;
        }

        #MainMenu,
        footer,
        header {
            visibility: hidden;
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #111113 0%, #0d0d0f 100%);
            border-right: 1px solid var(--sf-border-subtle);
        }

        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3,
        [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] label {
            color: var(--sf-text);
        }

        [data-testid="stSidebar"] .block-container {
            padding-top: 1.2rem;
        }

        .sf-hero {
            position: relative;
            overflow: hidden;
            border: 1px solid var(--sf-border);
            border-radius: 22px;
            padding: 1.5rem 1.6rem;
            margin-bottom: 1.1rem;
            background: linear-gradient(130deg, rgba(24, 24, 27, 0.94) 0%, rgba(17, 17, 19, 0.94) 100%);
            box-shadow: var(--sf-shadow);
        }

        .sf-hero::before {
            content: "";
            position: absolute;
            right: -70px;
            top: -70px;
            width: 220px;
            height: 220px;
            border-radius: 50%;
            background: radial-gradient(circle at center, var(--sf-accent-glow), rgba(255, 255, 255, 0));
        }

        .sf-title {
            font-size: clamp(1.7rem, 2.8vw, 2.25rem);
            font-weight: 800;
            line-height: 1.2;
            color: var(--sf-text);
            letter-spacing: -0.02em;
            margin: 0;
        }

        .sf-subtitle {
            margin-top: 0.55rem;
            color: var(--sf-muted);
            font-size: 0.99rem;
            max-width: 760px;
        }

        .sf-tag-row {
            display: flex;
            flex-wrap: wrap;
            gap: 0.55rem;
            margin-top: 1rem;
        }

        .sf-tag {
            font-size: 0.74rem;
            font-weight: 600;
            border-radius: 999px;
            border: 1px solid var(--sf-border);
            color: var(--sf-text);
            background: rgba(255, 255, 255, 0.04);
            padding: 0.33rem 0.7rem;
        }

        .sf-status-pill {
            display: inline-flex;
            align-items: center;
            gap: 0.4rem;
            font-size: 0.78rem;
            font-weight: 700;
            border-radius: 999px;
            padding: 0.35rem 0.72rem;
            border: 1px solid rgba(59, 130, 246, 0.5);
            background: rgba(59, 130, 246, 0.16);
            color: #bfdbfe;
            margin-top: 0.85rem;
        }

        .sf-status-pill::before {
            content: "";
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: var(--sf-accent-2);
            box-shadow: 0 0 0 0 rgba(59, 130, 246, 0.65);
            animation: sf-pulse 2s ease-in-out infinite;
        }

        .sf-kpi-title {
            margin: 1rem 0 0.65rem;
            color: var(--sf-muted);
            font-size: 0.94rem;
            font-weight: 700;
        }

        .sf-section-title {
            margin: 0.2rem 0 0.65rem;
            color: var(--sf-text);
            font-weight: 700;
            font-size: 1.05rem;
        }

        .sf-empty {
            border: 1px dashed var(--sf-border);
            border-radius: var(--sf-radius-lg);
            padding: 1rem 1.15rem;
            margin-bottom: 1rem;
            background: linear-gradient(180deg, rgba(24, 24, 27, 0.95) 0%, rgba(17, 17, 19, 0.95) 100%);
        }

        .sf-empty-copy {
            color: var(--sf-muted);
            font-size: 0.96rem;
        }

        [data-testid="metric-container"] {
            background: linear-gradient(180deg, rgba(24, 24, 27, 0.98) 0%, rgba(17, 17, 19, 0.98) 100%);
            border: 1px solid var(--sf-border-subtle);
            border-radius: var(--sf-radius-md);
            box-shadow: 0 10px 20px rgba(0, 0, 0, 0.35);
            padding: 0.9rem 1rem;
        }

        [data-testid="metric-container"] label {
            color: var(--sf-muted) !important;
        }

        [data-testid="metric-container"] [data-testid="stMetricValue"] {
            color: var(--sf-text);
            font-weight: 750;
        }

        [data-testid="stChatMessage"] {
            border: 1px solid var(--sf-border-subtle);
            border-radius: var(--sf-radius-md);
            background: rgba(24, 24, 27, 0.95);
            box-shadow: 0 8px 18px rgba(0, 0, 0, 0.35);
        }

        [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] p {
            color: var(--sf-text);
            line-height: 1.5;
        }

        .stButton > button,
        [data-testid="stDownloadButton"] button {
            border: 1px solid rgba(255, 255, 255, 0.3);
            border-radius: 10px;
            background: linear-gradient(135deg, #ffffff 0%, #e4e4e7 100%);
            color: #09090b;
            font-weight: 700;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
            box-shadow: 0 8px 16px rgba(255, 255, 255, 0.12);
        }

        .stButton > button:hover,
        [data-testid="stDownloadButton"] button:hover {
            transform: translateY(-1px);
            background: linear-gradient(135deg, var(--sf-accent-hover) 0%, #d4d4d8 100%);
            box-shadow: 0 10px 22px rgba(255, 255, 255, 0.18);
        }

        .stTextInput > div > div > input,
        .stTextArea > div > div > textarea,
        .stNumberInput input,
        .stSelectbox > div > div,
        [data-baseweb="select"] > div,
        [data-testid="stFileUploaderDropzone"] {
            border-radius: 10px !important;
            border: 1px solid var(--sf-border) !important;
            background: var(--sf-surface) !important;
            color: var(--sf-text) !important;
        }

        [data-testid="stFileUploaderDropzone"] {
            border-style: dashed !important;
            border-width: 1.5px !important;
            box-shadow: inset 0 0 0 1px rgba(255, 255, 255, 0.03);
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }

        [data-testid="stFileUploaderDropzone"]:hover {
            transform: translateY(-1px);
            box-shadow: 0 12px 24px rgba(0, 0, 0, 0.35);
        }

        .stChatInputContainer > div {
            border-top: 1px solid var(--sf-border-subtle);
            background: rgba(9, 9, 11, 0.88);
            backdrop-filter: blur(4px);
        }

        .stChatInputContainer textarea {
            border-radius: 12px !important;
            border: 1px solid var(--sf-border) !important;
            background: var(--sf-surface) !important;
            color: var(--sf-text) !important;
        }

        [data-testid="stExpander"] {
            border: 1px solid var(--sf-border-subtle);
            border-radius: 10px;
            background: var(--sf-surface);
        }

        [data-testid="stExpander"] details summary {
            font-weight: 600;
            color: var(--sf-text);
        }

        [data-testid="stDataFrame"] {
            border: 1px solid var(--sf-border-subtle);
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 10px 22px rgba(0, 0, 0, 0.32);
        }

        .stAlert {
            border-radius: 12px;
            border: 1px solid var(--sf-border);
            background: var(--sf-surface);
        }

        a {
            color: var(--sf-accent-2);
            font-weight: 600;
        }

        .stSpinner > div {
            border-top-color: var(--sf-accent) !important;
        }

        .stDivider {
            border-color: var(--sf-border-subtle) !important;
        }

        [data-testid="stMarkdownContainer"] p,
        [data-testid="stMarkdownContainer"] li,
        [data-testid="stMarkdownContainer"] span,
        .stCaption,
        .st-emotion-cache-16txtl3,
        .st-emotion-cache-10trblm {
            color: var(--sf-text);
        }

        [data-testid="stMarkdownContainer"] small,
        [data-testid="stCaptionContainer"] {
            color: var(--sf-muted) !important;
        }

        code {
            font-family: 'IBM Plex Mono', monospace !important;
            font-size: 0.84em !important;
            color: var(--sf-accent) !important;
            background: rgba(255, 255, 255, 0.06) !important;
        }

        @media (prefers-reduced-motion: reduce) {
            *, *::before, *::after {
                animation-duration: 0.01ms !important;
                animation-iteration-count: 1 !important;
                transition-duration: 0.01ms !important;
                scroll-behavior: auto !important;
            }
        }

        @keyframes sf-pulse {
            0% { box-shadow: 0 0 0 0 rgba(59, 130, 246, 0.55); }
            70% { box-shadow: 0 0 0 8px rgba(59, 130, 246, 0); }
            100% { box-shadow: 0 0 0 0 rgba(59, 130, 246, 0); }
        }

        @media (max-width: 760px) {
            .block-container {
                padding-top: 1.2rem;
                padding-left: 0.8rem;
                padding-right: 0.8rem;
            }

            .sf-hero {
                padding: 1rem;
            }

            .sf-title {
                font-size: 1.45rem;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Data Analyst — StarForge",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_styles()

# ── Header ───────────────────────────────────────────────────────────────────
st.markdown(
    """
    <section class="sf-hero">
        <h1 class="sf-title">AI Data Analyst</h1>
        <p class="sf-subtitle">
            Upload any CSV, ask data questions in plain English, and get instant insights with
            auto-generated charts.
        </p>
        <div class="sf-tag-row">
            <span class="sf-tag">Natural-Language Queries</span>
            <span class="sf-tag">Instant Visuals</span>
            <span class="sf-tag">Private CSV Workflow</span>
        </div>
    </section>
    """,
    unsafe_allow_html=True,
)
st.divider()

# ── Session state ─────────────────────────────────────────────────────────────
for key, default in [("df", None),("agent", None),("history", []),("file_name", None)]:
    if key not in st.session_state:
        st.session_state[key] = default

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.header("📁 Your Data")
    st.caption("Upload a CSV to start a conversational data analysis session.")
    uploaded_file = st.file_uploader("Upload a CSV file", type="csv")

    if uploaded_file and st.session_state.file_name != uploaded_file.name:
        with st.spinner("Loading data..."):
            try:
                df = load_csv(uploaded_file)
                st.session_state.df = df
                st.session_state.agent = build_agent(df)
                st.session_state.file_name = uploaded_file.name
                st.session_state.history = []
                st.success(f"✅ {df.shape[0]} rows × {df.shape[1]} columns")
            except Exception as e:
                st.error(f"Error: {e}")

    if st.session_state.df is not None:
        df = st.session_state.df
        summary = get_data_summary(df)
        st.markdown('<div class="sf-status-pill">Ready for analysis</div>', unsafe_allow_html=True)
        st.markdown('<div class="sf-kpi-title">Snapshot</div>', unsafe_allow_html=True)
        st.subheader("📋 Dataset Summary")
        col_a, col_b = st.columns(2)
        col_a.metric("Rows", summary["rows"])
        col_b.metric("Columns", summary["columns"])
        with st.expander("📌 Columns & types"):
            for c in summary["column_names"]:
                st.write(f"• `{c}` — {summary['dtypes'][c]}")
        with st.expander("👁️ Data preview"):
            st.dataframe(df.head(5), use_container_width=True)

    st.divider()
    st.caption("🔒 Your data stays local. Only questions are sent to OpenAI.")

# ── Main: chat ────────────────────────────────────────────────────────────────
if st.session_state.df is None:
    st.markdown(
        """
        <div class="sf-empty">
            <div class="sf-section-title">Get Started</div>
            <div class="sf-empty-copy">
                Upload a CSV in the sidebar, then ask your first question in plain English.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("<div class='sf-section-title'>💡 Example Questions</div>", unsafe_allow_html=True)
    for q in [
        "What is the total revenue by region?",
        "Show me a bar chart of monthly sales",
        "Which product has the highest average rating?",
        "What is the correlation between units sold and revenue?",
    ]:
        st.markdown(f"- _{q}_")
else:
    overview = get_data_summary(st.session_state.df)
    numeric_cols = len(st.session_state.df.select_dtypes(include="number").columns)
    total_missing = int(st.session_state.df.isnull().sum().sum())

    st.markdown("<div class='sf-kpi-title'>Quick Dataset KPIs</div>", unsafe_allow_html=True)
    kpi_a, kpi_b, kpi_c, kpi_d = st.columns(4)
    kpi_a.metric("Rows", overview["rows"])
    kpi_b.metric("Columns", overview["columns"])
    kpi_c.metric("Numeric Fields", numeric_cols)
    kpi_d.metric("Missing Cells", total_missing)

    st.markdown("<div class='sf-section-title'>Conversation</div>", unsafe_allow_html=True)
    for item in st.session_state.history:
        with st.chat_message("user"):
            st.write(item["question"])
        with st.chat_message("assistant"):
            st.write(item["answer"])
            if item.get("figure"):
                st.pyplot(item["figure"])

    if question := st.chat_input("Ask a question about your data..."):
        with st.chat_message("user"):
            st.write(question)
        with st.chat_message("assistant"):
            with st.spinner("Analysing..."):
                result = ask_agent(st.session_state.agent, question)
            st.write(result["answer"])
            if result["figure"]:
                st.pyplot(result["figure"])
        st.session_state.history.append({
            "question": question,
            "answer": result["answer"],
            "figure": result["figure"],
        })
        st.rerun()

# ── Footer ────────────────────────────────────────────────────────────────────
st.divider()
st.caption("Built by [StarForge](https://starforge-website-f153c.web.app/) · Powered by GPT-4o-mini + LangChain")
