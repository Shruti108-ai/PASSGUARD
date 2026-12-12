
from pathlib import Path
import streamlit as st

# ==========================================================
# PASSGUARD — SECURITY LEARNING PLATFORM
# ==========================================================

st.set_page_config(
    page_title="PASSGUARD | Security Academy",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="collapsed"
)

BASE_DIR = Path(__file__).resolve().parent
CSS_DIR = BASE_DIR / "assets" / "css"

# ==========================================================
# LOAD EXTERNAL CSS
# ==========================================================

css_files = [
    CSS_DIR / "theme.css",
    CSS_DIR / "style.css",
    CSS_DIR / "responsive.css"
]

combined_css = ""

for css_file in css_files:
    if css_file.exists():
        combined_css += css_file.read_text(encoding="utf-8") + "\n"

# ==========================================================
# GLOBAL DESIGN SYSTEM
# ==========================================================

st.html(f"""
<style>
{combined_css}

/* ======================================================
   THEME VARIABLES
====================================================== */

:root {{
    --pg-bg: var(--background-color, #F4F7FB);
    --pg-surface: var(--secondary-background-color, #FFFFFF);
    --pg-text: var(--text-color, #172B4D);
    --pg-accent: var(--primary-color, #1769AA);
    --pg-muted: color-mix(in srgb, var(--pg-text) 65%, transparent);
    --pg-border: color-mix(in srgb, var(--pg-text) 14%, transparent);
}}

/* ======================================================
   REMOVE SIDEBAR
====================================================== */

[data-testid="stSidebar"],
[data-testid="collapsedControl"] {{
    display: none !important;
}}

/* ======================================================
   MAIN APPLICATION
====================================================== */

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {{
    background: var(--pg-bg) !important;
    color: var(--pg-text) !important;
}}

[data-testid="stHeader"] {{
    background: var(--pg-bg) !important;
}}

.block-container {{
    max-width: 1350px !important;
    padding-top: 1.5rem !important;
    padding-bottom: 3rem !important;
}}

/* ======================================================
   TOP NAVIGATION
====================================================== */

.pg-navbar {{
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 13px 18px;
    margin-bottom: 26px;
    background: var(--pg-surface);
    border: 1px solid var(--pg-border);
    border-radius: 10px;
}}

.pg-brand {{
    color: var(--pg-accent);
    font-size: 23px;
    font-weight: 800;
    letter-spacing: -0.8px;
}}

.pg-brand-sub {{
    color: var(--pg-muted);
    font-size: 10px;
    letter-spacing: 1.1px;
    font-weight: 700;
}}

.pg-navbar a {{
    color: var(--pg-text) !important;
    text-decoration: none !important;
    font-size: 13px;
    font-weight: 650;
}}

.pg-navbar a:hover {{
    color: var(--pg-accent) !important;
}}

/* Streamlit page links in navigation */

[data-testid="stPageLink"] {{
    padding: 7px 3px;
}}

[data-testid="stPageLink"] a {{
    color: var(--pg-text) !important;
    font-weight: 650 !important;
    text-decoration: none !important;
}}

[data-testid="stPageLink"] a:hover {{
    color: var(--pg-accent) !important;
}}

/* ======================================================
   WELCOME BANNER
====================================================== */

.pg-welcome {{
    background: var(--pg-surface);
    border: 1px solid var(--pg-border);
    border-radius: 14px;
    padding: 42px;
    margin-bottom: 32px;
}}

.pg-eyebrow {{
    color: var(--pg-accent);
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.5px;
    margin-bottom: 15px;
}}

.pg-welcome h1 {{
    color: var(--pg-text);
    font-size: clamp(30px, 4vw, 43px);
    font-weight: 800;
    line-height: 1.2;
    margin: 0 0 14px 0;
}}

.pg-welcome p {{
    color: var(--pg-muted);
    font-size: 15px;
    line-height: 1.8;
    max-width: 760px;
    margin-bottom: 0;
}}

/* ======================================================
   SECTION HEADINGS
====================================================== */

.pg-section-label {{
    color: var(--pg-accent);
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.3px;
    margin-top: 30px;
    margin-bottom: 8px;
}}

.pg-section-title {{
    color: var(--pg-text);
    font-size: 26px;
    font-weight: 750;
    margin-bottom: 7px;
}}

.pg-section-description {{
    color: var(--pg-muted);
    font-size: 14px;
    line-height: 1.7;
    margin-bottom: 22px;
}}

/* ======================================================
   OVERVIEW CARDS
====================================================== */

.pg-stat {{
    background: var(--pg-surface);
    border: 1px solid var(--pg-border);
    border-radius: 10px;
    padding: 20px;
    min-height: 105px;
}}

.pg-stat-value {{
    color: var(--pg-accent);
    font-size: 27px;
    font-weight: 800;
}}

.pg-stat-label {{
    color: var(--pg-muted);
    font-size: 12px;
    margin-top: 6px;
}}

/* ======================================================
   COURSE-STYLE MODULE CARDS
====================================================== */

.pg-course {{
    background: var(--pg-surface);
    border: 1px solid var(--pg-border);
    border-radius: 11px;
    overflow: hidden;
    min-height: 270px;
    margin-bottom: 8px;
    transition: border-color .2s ease, transform .2s ease;
}}

.pg-course:hover {{
    border-color: var(--pg-accent);
    transform: translateY(-3px);
}}

.pg-course-banner {{
    height: 105px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 39px;
    background: color-mix(in srgb, var(--pg-accent) 12%, var(--pg-surface));
}}

.pg-course-body {{
    padding: 19px;
}}

.pg-course-category {{
    color: var(--pg-accent);
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1px;
    margin-bottom: 9px;
}}

.pg-course-title {{
    color: var(--pg-text);
    font-size: 18px;
    font-weight: 750;
    margin-bottom: 9px;
}}

.pg-course-description {{
    color: var(--pg-muted);
    font-size: 12px;
    line-height: 1.7;
    min-height: 62px;
}}

/* ======================================================
   LEARNING PANEL
====================================================== */

.pg-panel {{
    background: var(--pg-surface);
    border: 1px solid var(--pg-border);
    border-radius: 11px;
    padding: 23px;
    height: 100%;
}}

.pg-panel-title {{
    color: var(--pg-text);
    font-size: 18px;
    font-weight: 750;
    margin-bottom: 17px;
}}

.pg-list-item {{
    padding: 13px 0;
    border-bottom: 1px solid var(--pg-border);
}}

.pg-list-item:last-child {{
    border-bottom: none;
}}

.pg-list-title {{
    color: var(--pg-text);
    font-size: 13px;
    font-weight: 700;
}}

.pg-list-description {{
    color: var(--pg-muted);
    font-size: 12px;
    margin-top: 5px;
    line-height: 1.6;
}}

/* ======================================================
   BUTTONS
====================================================== */

.stButton > button {{
    width: 100%;
    min-height: 41px;
    border-radius: 7px;
    font-weight: 700;
}}

.stButton > button[kind="primary"] {{
    background: var(--pg-accent) !important;
    color: white !important;
}}

/* ======================================================
   FOOTER
====================================================== */

.pg-footer {{
    border-top: 1px solid var(--pg-border);
    padding: 25px 10px;
    margin-top: 40px;
    text-align: center;
    color: var(--pg-muted);
    font-size: 12px;
}}

.pg-footer strong {{
    color: var(--pg-accent);
    font-size: 15px;
}}

/* ======================================================
   RESPONSIVE
====================================================== */

@media(max-width: 768px) {{
    .pg-welcome {{
        padding: 25px;
    }}

    .pg-section-title {{
        font-size: 22px;
    }}

    .pg-course {{
        min-height: auto;
    }}
}}
</style>
""")

# ==========================================================
# TOP NAVIGATION BAR
# ==========================================================

nav_cols = st.columns([1.7, 1, 1, 1, 1, 1])

with nav_cols[0]:
    st.markdown(
        """
        <div style="padding-top:5px">
            <div class="pg-brand">🔐 PASSGUARD</div>
            <div class="pg-brand-sub">SECURITY ACADEMY</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with nav_cols[1]:
    st.page_link("app.py", label="Home", icon="🏠")

with nav_cols[2]:
    st.page_link("pages/2_Analyzer.py", label="Analyzer", icon="🛡️")

with nav_cols[3]:
    st.page_link("pages/3_Generator.py", label="Generator", icon="🔑")

with nav_cols[4]:
    st.page_link("pages/4_Reports.py", label="Reports", icon="📊")

with nav_cols[5]:
    st.page_link("pages/7_Vault.py", label="Vault", icon="🔐")

st.divider()

# ==========================================================
# WELCOME SECTION
# ==========================================================

st.html("""
<div class="pg-welcome">

    <div class="pg-eyebrow">
        YOUR PERSONAL SECURITY LEARNING SPACE
    </div>

    <h1>
        Learn. Secure. Protect.
    </h1>

    <p>
        Build stronger digital security habits with PASSGUARD.
        Explore password analysis, secure password generation,
        security reports and encrypted credential management.
    </p>

</div>
""")

# ==========================================================
# WORKSPACE OVERVIEW
# ==========================================================

st.html("""
<div class="pg-section-label">YOUR WORKSPACE</div>
<div class="pg-section-title">Security at a glance</div>
<div class="pg-section-description">
Explore the capabilities available in your security platform.
</div>
""")

stats = [
    ("06", "Security modules"),
    ("AI", "AI assistance"),
    ("AES", "Encrypted vault"),
    ("PDF", "Security reports")
]

stat_cols = st.columns(4, gap="medium")

for col, (value, label) in zip(stat_cols, stats):
    with col:
        st.html(f"""
        <div class="pg-stat">
            <div class="pg-stat-value">{value}</div>
            <div class="pg-stat-label">{label}</div>
        </div>
        """)

# ==========================================================
# SECURITY MODULE CATALOG
# ==========================================================

st.html("""
<div class="pg-section-label">EXPLORE YOUR TOOLS</div>
<div class="pg-section-title">Discover security modules</div>
<div class="pg-section-description">
Choose a module to explore its tools and capabilities.
</div>
""")

modules = [
    {
        "icon": "🛡️",
        "category": "MODULE 01 • PASSWORD SECURITY",
        "title": "Password Analyzer",
        "description": "Evaluate password strength, entropy, character combinations and potential weaknesses.",
        "page": "pages/2_Analyzer.py",
        "key": "analyzer"
    },
    {
        "icon": "🔑",
        "category": "MODULE 02 • SECURE GENERATION",
        "title": "Password Generator",
        "description": "Generate strong random passwords with customizable length and character settings.",
        "page": "pages/3_Generator.py",
        "key": "generator"
    },
    {
        "icon": "📊",
        "category": "MODULE 03 • SECURITY INSIGHTS",
        "title": "Security Reports",
        "description": "Review password assessments and create downloadable PDF reports.",
        "page": "pages/4_Reports.py",
        "key": "reports"
    },
    {
        "icon": "🤖",
        "category": "MODULE 04 • AI ASSISTANCE",
        "title": "PASSGUARD AI",
        "description": "Explore password security concepts and receive AI-powered guidance.",
        "page": "pages/6_AI_Assistant.py",
        "key": "ai"
    },
    {
        "icon": "🔐",
        "category": "MODULE 05 • CREDENTIAL MANAGEMENT",
        "title": "Password Vault",
        "description": "Manage credentials using encrypted vault storage.",
        "page": "pages/7_Vault.py",
        "key": "vault"
    },
    {
        "icon": "📚",
        "category": "MODULE 06 • PLATFORM INFORMATION",
        "title": "About PASSGUARD",
        "description": "Explore the application's architecture, technology stack and security features.",
        "page": "pages/5_About.py",
        "key": "about"
    }
]

for start in range(0, len(modules), 3):
    row = modules[start:start + 3]
    columns = st.columns(3, gap="large")

    for col, module in zip(columns, row):
        with col:
            st.html(f"""
            <div class="pg-course">

                <div class="pg-course-banner">
                    {module["icon"]}
                </div>

                <div class="pg-course-body">

                    <div class="pg-course-category">
                        {module["category"]}
                    </div>

                    <div class="pg-course-title">
                        {module["title"]}
                    </div>

                    <div class="pg-course-description">
                        {module["description"]}
                    </div>

                </div>
            </div>
            """)

            if st.button(
                "Explore module →",
                key=f"module_{module['key']}",
                type="primary"
            ):
                st.switch_page(module["page"])

# ==========================================================
# SECURITY LEARNING AREA
# ==========================================================

st.html("""
<div class="pg-section-label">BUILD BETTER SECURITY HABITS</div>
<div class="pg-section-title">Your security knowledge center</div>
<div class="pg-section-description">
Simple practices that help protect your digital identity.
</div>
""")

left, right = st.columns([1.3, 1], gap="large")

with left:
    st.html("""
    <div class="pg-panel">

        <div class="pg-panel-title">
            Essential security practices
        </div>

        <div class="pg-list-item">
            <div class="pg-list-title">🔑 Create strong passwords</div>
            <div class="pg-list-description">
                Use long and unique passwords for your accounts.
            </div>
        </div>

        <div class="pg-list-item">
            <div class="pg-list-title">🔄 Avoid password reuse</div>
            <div class="pg-list-description">
                Use different passwords across different services.
            </div>
        </div>

        <div class="pg-list-item">
            <div class="pg-list-title">🔒 Protect your credentials</div>
            <div class="pg-list-description">
                Keep your master password private and secure.
            </div>
        </div>

        <div class="pg-list-item">
            <div class="pg-list-title">🧠 Keep learning</div>
            <div class="pg-list-description">
                Understand common password security risks.
            </div>
        </div>

    </div>
    """)

with right:
    st.html("""
    <div class="pg-panel">

        <div class="pg-panel-title">
            🔐 Privacy matters
        </div>

        <div class="pg-list-description">
            PASSGUARD brings password analysis, secure
            generation, reporting and encrypted credential
            management together.
        </div>

        <br>

        <div class="pg-list-title">
            Remember:
        </div>

        <div class="pg-list-description">
            • Never share real passwords with AI.<br>
            • Keep your master password confidential.<br>
            • Avoid storing API keys in plain text.<br>
            • Use unique passwords for your accounts.
        </div>

    </div>
    """)

# ==========================================================
# FOOTER
# ==========================================================

st.html("""
<div class="pg-footer">
    <strong>🔐 PASSGUARD</strong>
    <br><br>
    YOUR PERSONAL PASSWORD SECURITY PLATFORM
    <br><br>
    Learn. Secure. Protect.
</div>
""")
