
import streamlit as st

from password_generator import generate_password
from password_checker import analyze_password
from password_entropy import calculate_entropy


# ==========================================
# PASSGUARD | SECURE PASSWORD GENERATOR
# ==========================================

st.set_page_config(
    page_title="PASSGUARD | Generator",
    page_icon="🔑",
    layout="wide"
)


# ==========================================
# PREMIUM STYLING
# ==========================================

st.markdown("""

<style>

/* =========================================
   PASSGUARD - GENERATOR DARK THEME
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

/* HEADINGS */

h1, h2, h3 {
    color: #f1f5f9;
}

p, label, .stMarkdown {
    color: #cbd5e1;
}

/* GENERATOR CARDS */

.generator-card,
.password-card,
.settings-card {
    background: #121e30;
    border: 1px solid #273b56;
    border-radius: 14px;
    padding: 23px;
    margin-bottom: 18px;
}

.section-label {
    color: #60a5fa;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
}

.section-title {
    color: #f1f5f9;
    font-size: 23px;
    font-weight: 800;
    margin-bottom: 16px;
}

/* INPUTS */

.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background: #121e30;
    color: #f1f5f9;
    border: 1px solid #344b68;
    border-radius: 9px;
}

.stSelectbox div[data-baseweb="select"] {
    background: #121e30;
    color: #f1f5f9;
}

/* CHECKBOXES */

.stCheckbox label {
    color: #dce6f4;
}

/* SLIDERS */

.stSlider {
    color: #60a5fa;
}

/* BUTTONS */

div.stButton > button,
div.stDownloadButton > button {
    background: #142b49;
    color: #bfdbfe;
    border: 1px solid #345273;
    border-radius: 9px;
    font-weight: 750;
    min-height: 43px;
    transition: all 0.2s ease;
}

div.stButton > button:hover,
div.stDownloadButton > button:hover {
    background: #1d4169;
    border-color: #60a5fa;
    color: #ffffff;
}

/* PASSWORD DISPLAY */

code {
    background: #17263b;
    color: #93c5fd;
    border: 1px solid #304968;
    border-radius: 8px;
}

/* ALERTS */

div[data-testid="stAlert"] {
    background: #14243a;
    border: 1px solid #345273;
    border-radius: 10px;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: #0e1929;
    border-right: 1px solid #24354d;
}

section[data-testid="stSidebar"] * {
    color: #dce6f4;
}

/* DIVIDERS */

hr {
    border-color: #27364c;
}

</style>
""", unsafe_allow_html=True)



# ==========================================
# HERO
# ==========================================

st.markdown("""
<div class="generator-hero">
    <div class="generator-tag">PASSGUARD / SECURITY MODULE 02</div>
    <div class="generator-title">Secure Password Generator</div>
    <div class="generator-description">
        Create strong, unpredictable passwords using
        cryptographically secure random generation.
        Customize your password according to your security requirements.
    </div>
</div>
""", unsafe_allow_html=True)


# ==========================================
# GENERATOR SETTINGS
# ==========================================

st.markdown(
    '<div class="section-label">01 / CONFIGURATION</div>',
    unsafe_allow_html=True
)

st.subheader("Customize your password")

with st.container(border=True):

    length = st.slider(
        "Password Length",
        min_value=8,
        max_value=64,
        value=20,
        step=1
    )

    st.caption(f"Selected password length: {length} characters")

    st.markdown("**Character combinations**")

    col1, col2 = st.columns(2)

    with col1:
        use_uppercase = st.checkbox(
            "Uppercase letters (A–Z)",
            value=True
        )

        use_lowercase = st.checkbox(
            "Lowercase letters (a–z)",
            value=True
        )

    with col2:
        use_numbers = st.checkbox(
            "Numbers (0–9)",
            value=True
        )

        use_symbols = st.checkbox(
            "Special characters (!@#$...)",
            value=True
        )

    generate_clicked = st.button(
        "Generate Secure Password",
        type="primary",
        use_container_width=True
    )


# ==========================================
# GENERATE PASSWORD
# ==========================================

if generate_clicked:

    try:
        if not any([
            use_uppercase,
            use_lowercase,
            use_numbers,
            use_symbols
        ]):
            st.warning(
                "Select at least one character type."
            )

        else:
            generated_password = generate_password(
                length=length,
                use_uppercase=use_uppercase,
                use_lowercase=use_lowercase,
                use_numbers=use_numbers,
                use_symbols=use_symbols
            )

            st.session_state["generated_password"] = generated_password

            st.success(
                "A new secure password has been generated."
            )

    except ValueError as error:
        st.warning(str(error))

    except Exception:
        st.error(
            "Password generation failed. Please try again."
        )


# ==========================================
# GENERATED PASSWORD
# ==========================================

if "generated_password" in st.session_state:

    generated_password = st.session_state["generated_password"]

    st.divider()

    st.markdown(
        '<div class="section-label">02 / GENERATED CREDENTIAL</div>',
        unsafe_allow_html=True
    )

    st.subheader("Your Generated Password")

    st.markdown(
        f'<div class="password-output">{generated_password}</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Keep this password private. Do not share it with anyone."
    )

    st.code(
        generated_password,
        language=None
    )

    st.download_button(
        label="Download Password as TXT",
        data=generated_password,
        file_name="PASSGUARD_Generated_Password.txt",
        mime="text/plain",
        use_container_width=True
    )

    # ======================================
    # PASSWORD QUALITY
    # ======================================

    st.markdown(
        '<div class="section-label">03 / SECURITY EVALUATION</div>',
        unsafe_allow_html=True
    )

    st.subheader("Generated Password Assessment")

    try:
        analysis = analyze_password(generated_password)
        entropy = calculate_entropy(generated_password)

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Strength",
                str(analysis["strength"])
            )

        with col2:
            st.metric(
                "ZXCVBN Score",
                f'{analysis["score"]}/4'
            )

        with col3:
            st.metric(
                "Entropy",
                f'{entropy["entropy"]} bits'
            )

        if analysis["score"] >= 3:
            st.success(
                "The generated password received a strong "
                "ZXCVBN assessment."
            )
        else:
            st.info(
                "Consider generating another password "
                "or adjusting the character settings."
            )

    except Exception:
        st.warning(
            "Password generated successfully, but its "
            "additional security assessment is unavailable."
        )


# ==========================================
# SECURITY GUIDANCE
# ==========================================

st.divider()

st.markdown(
    '<div class="section-label">04 / SECURITY GUIDANCE</div>',
    unsafe_allow_html=True
)

st.subheader("Password Security Best Practices")

tips = [
    "Use a unique password for every account.",
    "Prefer longer passwords rather than predictable patterns.",
    "Include a variety of character types when supported.",
    "Never share passwords through messages or email.",
    "Store credentials in a trusted password manager."
]

for tip in tips:
    st.markdown(f"- {tip}")


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="generator-footer">
    PASSGUARD · SECURE PASSWORD GENERATOR
    <br><br>
    SECURE PASSWORDS. STRONGER DIGITAL PROTECTION.
</div>
""", unsafe_allow_html=True)
