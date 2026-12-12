
import streamlit as st


# ==========================================================
# PASSGUARD / ABOUT
# ==========================================================

st.markdown("""

<style>

/* =========================================
   PASSGUARD - ABOUT PAGE DARK THEME
   ========================================= */

.stApp {
    background: #0b1220;
    color: #e5eaf3;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

#MainMenu,
footer {
    visibility: hidden;
}

/* HERO */

.about-hero {
    background: linear-gradient(120deg, #142b4d, #17213d);
    border: 1px solid #29466e;
    border-radius: 16px;
    padding: 38px;
    margin-bottom: 28px;
}

.about-label {
    color: #60a5fa;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 12px;
}

.about-title {
    color: #f1f5f9;
    font-size: 25px;
    font-weight: 800;
    margin-bottom: 15px;
}

.about-text {
    color: #a9bad2;
    font-size: 13px;
    line-height: 1.9;
}

/* FEATURE CARDS */

.about-card {
    background: #121e30;
    border: 1px solid #273b56;
    border-radius: 13px;
    padding: 23px;
    min-height: 190px;
    margin-bottom: 15px;
    transition: border-color 0.2s ease;
}

.about-card:hover {
    border-color: #3b82f6;
}

.about-card-icon {
    font-size: 27px;
    margin-bottom: 13px;
}

.about-card-title {
    color: #eaf1fb;
    font-size: 16px;
    font-weight: 800;
    margin-bottom: 9px;
}

.about-card-description {
    color: #9aabc2;
    font-size: 12px;
    line-height: 1.8;
}

/* INFORMATION PANELS */

.about-panel {
    background: #121e30;
    border: 1px solid #273b56;
    border-radius: 15px;
    padding: 25px;
    margin-top: 16px;
    margin-bottom: 20px;
}

.about-panel-title {
    color: #eaf1fb;
    font-size: 17px;
    font-weight: 800;
    margin-bottom: 10px;
}

.about-panel-text {
    color: #9aabc2;
    font-size: 13px;
    line-height: 1.9;
}

/* MISSION PANEL */

.about-mission {
    background: linear-gradient(120deg, #142b4d, #17213d);
    border: 1px solid #345273;
    border-radius: 16px;
    padding: 34px;
    text-align: center;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: #0e1929;
    border-right: 1px solid #24354d;
}

section[data-testid="stSidebar"] * {
    color: #dce6f4;
}

/* FOOTER */

.about-footer {
    text-align: center;
    color: #718096;
    font-size: 10px;
    letter-spacing: 2px;
    padding-top: 35px;
}

/* DIVIDERS */

hr {
    border-color: #27364c;
}

</style>
""", unsafe_allow_html=True)



# ==========================================================
# HERO
# ==========================================================

st.html("""
<div style="
    background: linear-gradient(115deg, #122343, #211b46);
    border: 1px solid #5369b7;
    border-radius: 23px;
    padding: 42px;
    margin-bottom: 32px;
">
    <div style="
        color: #7dd3fc;
        font-size: 11px;
        font-weight: 850;
        letter-spacing: 3px;
    ">
        PASSGUARD / OUR STORY
    </div>

    <h1 style="
        color: #ffffff;
        font-size: 42px;
        font-weight: 850;
        margin-top: 18px;
        margin-bottom: 12px;
    ">
        Security Begins With Awareness.
    </h1>

    <p style="
        color: #b7c5dc;
        font-size: 14px;
        line-height: 1.9;
        max-width: 750px;
    ">
        PASSGUARD is a password security application designed
        to help users evaluate password strength, generate
        stronger passwords and manage credentials through
        a local encrypted vault.
    </p>
</div>
""")


# ==========================================================
# INTRODUCTION
# ==========================================================

st.html("""
<div class="about-label">01 / INTRODUCTION</div>
<div class="about-title">What is PASSGUARD?</div>

<div class="about-panel">
    <div class="about-panel-title">
        A Practical Approach to Password Security
    </div>

    <div class="about-panel-text">
        PASSGUARD brings together password analysis,
        password generation, security reports and credential
        management in one application.

        Its purpose is to make essential password security
        practices easier to understand and use.
    </div>
</div>
""")


# ==========================================================
# CORE FEATURES
# ==========================================================

st.html("""
<div class="about-label">02 / CORE CAPABILITIES</div>
<div class="about-title">What PASSGUARD Offers</div>
""")

features = [
    (
        "🔍",
        "Password Analyzer",
        "Evaluates password strength and provides feedback to help users improve password security."
    ),
    (
        "⚡",
        "Password Generator",
        "Creates random passwords using configurable length and character options."
    ),
    (
        "📄",
        "Security Reports",
        "Generates downloadable PDF reports containing password assessment information."
    ),
    (
        "🔐",
        "Encrypted Password Vault",
        "Stores credentials in encrypted form using authenticated encryption."
    ),
    (
        "🤖",
        "AI Assistant",
        "Provides password security guidance through an AI-powered assistant when configured."
    ),
    (
        "📊",
        "Security Awareness",
        "Helps users understand password strength, entropy and safer password practices."
    )
]

for start in range(0, len(features), 3):
    columns = st.columns(3)

    for column, feature in zip(columns, features[start:start + 3]):
        icon, title, description = feature

        with column:
            st.html(f"""
            <div class="about-card">
                <div class="about-card-icon">{icon}</div>
                <div class="about-card-title">{title}</div>
                <div class="about-card-description">
                    {description}
                </div>
            </div>
            """)


# ==========================================================
# TECHNOLOGY
# ==========================================================

st.html("""
<div class="about-label">03 / TECHNOLOGY STACK</div>
<div class="about-title">Built With Modern Technologies</div>
""")

tech_columns = st.columns(3)

technology = [
    (
        tech_columns[0],
        "🐍",
        "Python",
        "Core application logic, password processing and security operations."
    ),
    (
        tech_columns[1],
        "🌐",
        "Streamlit",
        "Interactive web interface and application navigation."
    ),
    (
        tech_columns[2],
        "🔒",
        "Cryptography",
        "AES-GCM authenticated encryption and key derivation for vault data."
    )
]

for column, icon, title, description in technology:
    with column:
        st.html(f"""
        <div class="about-card">
            <div class="about-card-icon">{icon}</div>
            <div class="about-card-title">{title}</div>
            <div class="about-card-description">
                {description}
            </div>
        </div>
        """)


# ==========================================================
# SECURITY APPROACH
# ==========================================================

st.html("""
<div class="about-label">04 / SECURITY APPROACH</div>
<div class="about-title">Security and Privacy Principles</div>

<div class="about-panel">
    <div class="about-panel-title">
        🔒 Protecting Stored Credentials
    </div>

    <div class="about-panel-text">
        The password vault uses AES-GCM authenticated
        encryption. A key is derived from the master password
        using the Scrypt key derivation function.

        The application is designed to keep vault records
        encrypted at rest. Users should still protect their
        master password and avoid storing real credentials
        in an experimental or untrusted environment.
    </div>
</div>

<div class="about-panel">
    <div class="about-panel-title">
        🛡️ Responsible Security Awareness
    </div>

    <div class="about-panel-text">
        Password strength estimates are guidance, not a
        guarantee against compromise. PASSGUARD is an
        educational project and has not been presented as
        an independently audited or production-grade
        password management service.
    </div>
</div>
""")


# ==========================================================
# MISSION
# ==========================================================

st.html("""
<div class="about-label">05 / OUR MISSION</div>

<div style="
    background: linear-gradient(115deg, #172c4c, #29204e);
    border: 1px solid #5266a5;
    border-radius: 21px;
    padding: 32px;
    text-align: center;
">
    <div style="
        color: #7dd3fc;
        font-size: 10px;
        font-weight: 850;
        letter-spacing: 3px;
    ">
        OUR PURPOSE
    </div>

    <h2 style="
        color: #ffffff;
        font-size: 27px;
        margin-top: 15px;
    ">
        Make Digital Security Understandable.
    </h2>

    <p style="
        color: #b7c5dc;
        font-size: 13px;
        line-height: 1.9;
        max-width: 750px;
        margin: 12px auto 0 auto;
    ">
        Our goal is to encourage stronger password habits
        through accessible tools, useful feedback and
        greater awareness of digital security.
    </p>
</div>
""")


# ==========================================================
# FOOTER
# ==========================================================

st.html("""
<div class="about-footer">
    PASSGUARD / ABOUT
    <br><br>
    BUILT FOR PASSWORD SECURITY AWARENESS
</div>
""")
