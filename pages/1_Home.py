import streamlit as st
import ui

st.set_page_config(
    page_title="PASSGUARD | Home",
    page_icon="🔐",
    layout="wide"
)

ui.render_top_nav()


# ==========================================================
# PASSGUARD — CYBER SECURITY COMMAND CENTER
# ==========================================================

# ==========================================================
# GLOBAL PAGE THEME
# ==========================================================

st.html("""
<style>

/* ==========================================
   FIXED NAVY APPLICATION BACKGROUND
========================================== */

html, body,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
.stApp {
    background-color: #07182D !important;
}

[data-testid="stHeader"] {
    background: transparent !important;
}

[data-testid="stMain"] .block-container {
    max-width: 1400px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #091A30 !important;
    border-right: 1px solid #203B59 !important;
}

[data-testid="stSidebar"] * {
    color: #E6F0FF !important;
}

/* ==========================================
   HERO SECTION
========================================== */

.pg-hero {
    background:
        radial-gradient(circle at 90% 10%, rgba(56,189,248,.22), transparent 35%),
        linear-gradient(120deg, #102B4C, #07182D) !important;
    border: 1px solid #294D70;
    border-radius: 18px;
    padding: 45px;
    margin-bottom: 35px;
    box-shadow: 0 12px 35px rgba(0,0,0,.25);
}

.pg-eyebrow {
    color: #38BDF8 !important;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 18px;
}

.pg-hero h1 {
    color: #FFFFFF !important;
    font-size: clamp(30px, 4vw, 46px);
    line-height: 1.2;
    font-weight: 800;
    margin: 0 0 18px 0;
}

.pg-hero p {
    color: #D5E4F4 !important;
    font-size: 15px;
    line-height: 1.8;
    max-width: 780px;
}

.pg-status {
    display: inline-block;
    margin-top: 15px;
    padding: 10px 16px;
    background: #123B37 !important;
    border: 1px solid #247C68;
    border-radius: 30px;
    color: #6EE7B7 !important;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1px;
}

/* ==========================================
   SECTION HEADINGS
========================================== */

.pg-section {
    margin-top: 38px;
    margin-bottom: 20px;
}

.pg-section-label {
    color: #38BDF8 !important;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 9px;
}

.pg-section-title {
    color: #FFFFFF !important;
    font-size: 26px;
    font-weight: 800;
    margin-bottom: 8px;
}

.pg-section-subtitle {
    color: #C5D4E5 !important;
    font-size: 13px;
    line-height: 1.7;
}

/* ==========================================
   METRIC CARDS
========================================== */

.pg-metric {
    background: #F8FAFF !important;
    border: 1px solid #DCE8F7;
    border-radius: 14px;
    padding: 23px;
    min-height: 125px;
    box-shadow: 0 5px 18px rgba(0,0,0,.15);
}

.pg-metric-value {
    color: #1764C0 !important;
    font-size: 29px;
    font-weight: 850;
    margin-bottom: 9px;
}

.pg-metric-label {
    color: #435B76 !important;
    font-size: 12px;
    font-weight: 700;
}

/* ==========================================
   FEATURE CARDS
========================================== */

.pg-feature {
    background: linear-gradient(145deg, #FFFFFF, #EDF4FC) !important;
    border: 1px solid #D5E3F2;
    border-radius: 15px;
    padding: 24px;
    min-height: 245px;
    margin-bottom: 12px;
    box-shadow: 0 6px 20px rgba(0,0,0,.14);
    transition: all .25s ease;
}

.pg-feature:hover {
    transform: translateY(-4px);
    border-color: #60A5FA;
    box-shadow: 0 12px 28px rgba(0,0,0,.20);
}

.pg-feature-icon {
    width: 49px;
    height: 49px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: #E1EEFF !important;
    border-radius: 12px;
    font-size: 25px;
    margin-bottom: 17px;
}

.pg-feature h3 {
    color: #183657 !important;
    font-size: 18px;
    font-weight: 800;
    margin: 0 0 10px 0;
}

.pg-feature-tag {
    color: #1764C0 !important;
    font-size: 9px;
    font-weight: 850;
    letter-spacing: 1px;
    margin-bottom: 12px;
}

.pg-feature p {
    color: #506780 !important;
    font-size: 12px;
    line-height: 1.8;
    margin: 0;
}

/* ==========================================
   NAVIGATION BUTTONS
========================================== */

.stButton > button {
    width: 100%;
    min-height: 43px;
    background: linear-gradient(110deg, #2563EB, #087F9C) !important;
    color: #FFFFFF !important;
    border: 1px solid #4389D9 !important;
    border-radius: 9px;
    font-weight: 750;
}

.stButton > button p,
.stButton > button span {
    color: #FFFFFF !important;
}

.stButton > button:hover {
    background: linear-gradient(110deg, #1D4ED8, #0E7490) !important;
    border-color: #67E8F9 !important;
}

/* ==========================================
   ACTIVITY CARDS
========================================== */

.pg-activity {
    display: flex;
    align-items: center;
    gap: 18px;
    background: #F8FAFF !important;
    border: 1px solid #DCE8F7;
    border-radius: 12px;
    padding: 18px 21px;
    margin-bottom: 11px;
}

.pg-activity-number {
    min-width: 42px;
    height: 42px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: #E4EFFF !important;
    color: #1764C0 !important;
    border-radius: 10px;
    font-size: 13px;
    font-weight: 850;
}

.pg-activity-title {
    color: #193957 !important;
    font-size: 13px;
    font-weight: 800;
}

.pg-activity-description {
    color: #526B84 !important;
    font-size: 11px;
    line-height: 1.6;
    margin-top: 5px;
}

/* ==========================================
   PRIVACY CENTER
========================================== */

.pg-privacy {
    background: linear-gradient(120deg, #EAF3FF, #F8FBFF) !important;
    border: 1px solid #C9DDF5;
    border-radius: 15px;
    padding: 28px;
    box-shadow: 0 6px 20px rgba(0,0,0,.15);
}

.pg-privacy h3 {
    color: #173B62 !important;
    font-size: 19px;
    font-weight: 850;
    margin-top: 0;
}

.pg-privacy p {
    color: #435B76 !important;
    font-size: 13px;
    line-height: 1.9;
}

.pg-privacy strong {
    color: #183D66 !important;
}

.pg-privacy ul {
    color: #435B76 !important;
    line-height: 2;
}

/* ==========================================
   FOOTER
========================================== */

.pg-footer {
    text-align: center;
    padding: 38px 10px 15px;
    color: #C5D4E5 !important;
    font-size: 11px;
    letter-spacing: 1px;
}

.pg-footer strong {
    color: #7DD3FC !important;
}

/* REMOVE DEFAULT THEME COLOR INTERFERENCE */

[data-testid="stMain"] {
    color: #EAF2FF !important;
}

</style>
""")


# ==========================================================
# HERO
# ==========================================================

st.html("""
<div class="pg-hero">

    <div class="pg-eyebrow">
        PASSGUARD • CYBER SECURITY COMMAND CENTER
    </div>

    <h1>
        Defend Your Digital Identity.
    </h1>

    <p>
        Take control of your password security with intelligent
        analysis, secure password generation, encrypted credential
        management and AI-powered security guidance.
    </p>

    <div class="pg-status">
        ● SECURITY WORKSPACE READY
    </div>

</div>
""")


# ==========================================================
# 01 — SYSTEM OVERVIEW
# ==========================================================

st.html("""
<div class="pg-section">
    <div class="pg-section-label">01 — SYSTEM OVERVIEW</div>
    <div class="pg-section-title">Security Infrastructure</div>
    <div class="pg-section-subtitle">
        Your PASSGUARD security capabilities at a glance.
    </div>
</div>
""")

metrics = [
    ("04", "Security Modules"),
    ("ACTIVE", "AI Assistance"),
    ("PDF", "Report Generation"),
    ("AES", "Vault Encryption")
]

columns = st.columns(4, gap="medium")

for col, (value, label) in zip(columns, metrics):
    with col:
        st.html(f"""
        <div class="pg-metric">
            <div class="pg-metric-value">{value}</div>
            <div class="pg-metric-label">{label}</div>
        </div>
        """)


# ==========================================================
# 02 — SECURITY OPERATIONS
# ==========================================================

st.html("""
<div class="pg-section">
    <div class="pg-section-label">02 — SECURITY OPERATIONS</div>
    <div class="pg-section-title">Security Toolkit</div>
    <div class="pg-section-subtitle">
        Access your password protection tools.
    </div>
</div>
""")

tools = [
    {
        "icon": "🛡️",
        "title": "Password Analyzer",
        "tag": "PASSWORD ANALYSIS ENGINE",
        "description": "Analyze password strength, entropy, character combinations and potential weaknesses.",
        "button": "Launch Analyzer",
        "page": "pages/2_Analyzer.py",
        "key": "home_analyzer"
    },
    {
        "icon": "🔑",
        "title": "Password Generator",
        "tag": "SECURE GENERATION ENGINE",
        "description": "Generate strong random passwords with customizable security settings.",
        "button": "Launch Generator",
        "page": "pages/3_Generator.py",
        "key": "home_generator"
    },
    {
        "icon": "📄",
        "title": "Security Reports",
        "tag": "SECURITY REPORT ENGINE",
        "description": "Review password assessments and access downloadable security reports.",
        "button": "View Reports",
        "page": "pages/4_Reports.py",
        "key": "home_reports"
    }
]

columns = st.columns(3, gap="large")

for col, tool in zip(columns, tools):
    with col:
        st.html(f"""
        <div class="pg-feature">
            <div class="pg-feature-icon">{tool["icon"]}</div>
            <h3>{tool["title"]}</h3>
            <div class="pg-feature-tag">{tool["tag"]}</div>
            <p>{tool["description"]}</p>
        </div>
        """)

        if st.button(tool["button"] + " →", key=tool["key"]):
            st.switch_page(tool["page"])


# ==========================================================
# 03 — INTELLIGENCE CENTER
# ==========================================================

st.html("""
<div class="pg-section">
    <div class="pg-section-label">03 — INTELLIGENCE CENTER</div>
    <div class="pg-section-title">Advanced Security Features</div>
    <div class="pg-section-subtitle">
        Explore additional PASSGUARD capabilities.
    </div>
</div>
""")

advanced_tools = [
    {
        "icon": "🤖",
        "title": "PASSGUARD AI",
        "tag": "AI-POWERED SECURITY ASSISTANCE",
        "description": "Explore password protection concepts and receive cybersecurity guidance.",
        "button": "Open AI Assistant",
        "page": "pages/6_AI_Assistant.py",
        "key": "home_ai"
    },
    {
        "icon": "🔐",
        "title": "Password Vault",
        "tag": "ENCRYPTED CREDENTIAL MANAGEMENT",
        "description": "Manage your credentials using the encrypted password vault.",
        "button": "Open Vault",
        "page": "pages/7_Vault.py",
        "key": "home_vault"
    },
    {
        "icon": "⚙️",
        "title": "About PASSGUARD",
        "tag": "APPLICATION INFORMATION",
        "description": "Explore the application's architecture and security capabilities.",
        "button": "Explore Platform",
        "page": "pages/5_About.py",
        "key": "home_about"
    }
]

columns = st.columns(3, gap="large")

for col, tool in zip(columns, advanced_tools):
    with col:
        st.html(f"""
        <div class="pg-feature">
            <div class="pg-feature-icon">{tool["icon"]}</div>
            <h3>{tool["title"]}</h3>
            <div class="pg-feature-tag">{tool["tag"]}</div>
            <p>{tool["description"]}</p>
        </div>
        """)

        if st.button(tool["button"] + " →", key=tool["key"]):
            st.switch_page(tool["page"])


# ==========================================================
# 04 — SYSTEM ACTIVITY
# ==========================================================

st.html("""
<div class="pg-section">
    <div class="pg-section-label">04 — SYSTEM ACTIVITY</div>
    <div class="pg-section-title">Available Operations</div>
    <div class="pg-section-subtitle">
        An overview of the operations supported by PASSGUARD.
    </div>
</div>
""")

activities = [
    ("01", "Password Assessment",
     "Evaluate password strength and identify weaknesses."),

    ("02", "Secure Password Generation",
     "Create passwords using configurable security options."),

    ("03", "Security Report Generation",
     "Generate downloadable password security assessments."),

    ("04", "Credential Management",
     "Access and manage credentials in the encrypted vault."),

    ("05", "AI Security Guidance",
     "Explore password protection and cybersecurity concepts.")
]

for number, title, description in activities:
    st.html(f"""
    <div class="pg-activity">
        <div class="pg-activity-number">{number}</div>
        <div>
            <div class="pg-activity-title">{title}</div>
            <div class="pg-activity-description">{description}</div>
        </div>
    </div>
    """)


# ==========================================================
# 05 — PRIVACY CENTER
# ==========================================================

st.html("""
<div class="pg-section">
    <div class="pg-section-label">05 — PRIVACY CENTER</div>
    <div class="pg-section-title">Security Begins with Privacy</div>
    <div class="pg-section-subtitle">
        Protecting your credentials starts with responsible security practices.
    </div>
</div>

<div class="pg-privacy">

    <h3>🔒 Privacy-First Architecture</h3>

    <p>
        PASSGUARD combines password assessment, secure generation,
        reporting and encrypted credential management in one
        security-focused application.
    </p>

    <hr style="border:0; border-top:1px solid #D5E3F2; margin:22px 0;">

    <p><strong>Security Recommendations</strong></p>

    <ul>
        <li>Never share real passwords with the AI assistant.</li>
        <li>Keep your master password confidential.</li>
        <li>Avoid storing API keys in plain text.</li>
        <li>Use unique and strong passwords for your accounts.</li>
    </ul>

    <p>
        Password analysis and encrypted vault storage are separate
        functions within PASSGUARD.
    </p>

</div>
""")


# ==========================================================
# FOOTER
# ==========================================================

st.html("""
<div class="pg-footer">

    <strong>🔐 PASSGUARD</strong>

    <br><br>

    CYBER SECURITY COMMAND CENTER

    <br><br>

    Secure Identity. Stronger Digital Defence.

</div>
""")
