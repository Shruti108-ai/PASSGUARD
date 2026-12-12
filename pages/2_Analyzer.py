
import streamlit as st

from password_checker import analyze_password
from password_entropy import calculate_entropy
from pdf_report import generate_pdf_report


# ==========================================
# PASSGUARD | PREMIUM PASSWORD ANALYZER
# ==========================================

st.markdown("""

<style>

/* =========================================
   PASSGUARD - ANALYZER DARK THEME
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

p, label {
    color: #cbd5e1;
}

.section-label {
    color: #60a5fa;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 10px;
}

.section-title {
    color: #f1f5f9;
    font-size: 23px;
    font-weight: 800;
    margin-bottom: 16px;
}

/* HERO */

.analyzer-hero {
    background: linear-gradient(120deg, #142b4d, #17213d);
    border: 1px solid #29466e;
    border-radius: 16px;
    padding: 34px;
    margin-bottom: 26px;
}

/* ANALYSIS CARDS */

.analysis-card,
.metric-card,
.result-card {
    background: #121e30;
    border: 1px solid #273b56;
    border-radius: 14px;
    padding: 22px;
    margin-bottom: 16px;
}

.metric-value {
    color: #f8fafc;
    font-size: 28px;
    font-weight: 850;
}

.metric-label {
    color: #94a3b8;
    font-size: 11px;
    font-weight: 750;
    letter-spacing: 1px;
}

/* INPUTS */

.stTextInput input,
.stTextArea textarea {
    background: #121e30;
    color: #f1f5f9;
    border: 1px solid #344b68;
    border-radius: 9px;
}

.stTextInput input:focus,
.stTextArea textarea:focus {
    border-color: #60a5fa;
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

/* PROGRESS */

.stProgress > div > div > div > div {
    background: #3b82f6;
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
# HERO SECTION
# ==========================================

st.markdown("""
<div class="analyzer-hero">
    <div class="analyzer-tag">PASSGUARD / SECURITY MODULE 01</div>
    <div class="analyzer-title">Password Security Analyzer</div>
    <div class="analyzer-description">
        Evaluate password strength, measure entropy and identify
        potential security weaknesses with the PASSGUARD analysis engine.
    </div>
</div>
""", unsafe_allow_html=True)


# ==========================================
# PASSWORD INPUT
# ==========================================

st.markdown(
    '<div class="section-label">01 / PASSWORD ASSESSMENT</div>',
    unsafe_allow_html=True
)

st.subheader("Analyze your password")

st.markdown("""
<div class="privacy-note">
    🔒 <strong>Privacy-first analysis</strong><br>
    Your password is processed for analysis and is not intentionally
    saved in the application's credential vault or analysis results.
    Avoid entering passwords that you actively use for important accounts.
</div>
""", unsafe_allow_html=True)

with st.form("password_analysis_form"):
    password = st.text_input(
        "Enter password",
        type="password",
        placeholder="Enter a password to evaluate",
        help="Your password will remain masked."
    )

    analyze_clicked = st.form_submit_button(
        "Analyze Password",
        type="primary",
        use_container_width=True
    )


# ==========================================
# RUN ANALYSIS
# ==========================================

if analyze_clicked:

    if not password:
        st.warning("Please enter a password before starting the analysis.")

    else:
        try:
            result = analyze_password(password)
            entropy_result = calculate_entropy(password)

            st.session_state["analysis_result"] = result
            st.session_state["entropy_result"] = entropy_result

            # Remove an older report when a new analysis is performed.
            st.session_state.pop("pdf_report_data", None)

            st.success("Password analysis completed successfully.")

        except Exception:
            st.error(
                "Unable to analyze the password. "
                "Please check the input and try again."
            )


# ==========================================
# SECURITY ASSESSMENT
# ==========================================

if "analysis_result" in st.session_state:

    result = st.session_state["analysis_result"]
    entropy_result = st.session_state["entropy_result"]

    st.divider()

    st.markdown(
        '<div class="section-label">02 / SECURITY INTELLIGENCE</div>',
        unsafe_allow_html=True
    )

    st.subheader("Your Security Assessment")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Password Strength",
            str(result["strength"])
        )

    with col2:
        st.metric(
            "ZXCVBN Score",
            f'{result["score"]}/4'
        )

    with col3:
        st.metric(
            "Password Entropy",
            f'{entropy_result["entropy"]} bits'
        )

    # ======================================
    # SECURITY SCORE
    # ======================================

    st.markdown(
        '<div class="section-label">03 / STRENGTH INDICATOR</div>',
        unsafe_allow_html=True
    )

    st.subheader("Strength Overview")

    score = result["score"]

    try:
        score_value = max(0, min(4, float(score)))
    except (TypeError, ValueError):
        score_value = 0

    st.progress(
        score_value / 4,
        text=f"ZXCVBN security score: {score_value:g}/4"
    )

    # ======================================
    # SECURITY CHECKS
    # ======================================

    st.markdown(
        '<div class="section-label">04 / SECURITY DIAGNOSTICS</div>',
        unsafe_allow_html=True
    )

    st.subheader("Password Security Checks")

    checks = result.get("checks", {})

    if checks:
        check_columns = st.columns(2)

        for index, (check, passed) in enumerate(checks.items()):

            with check_columns[index % 2]:

                label = check.replace("_", " ").title()

                if passed:
                    st.success(f"✓ {label}")
                else:
                    st.warning(f"⚠ {label}")

    else:
        st.info("No individual security checks are available.")

    # ======================================
    # COMMON PASSWORD DETECTION
    # ======================================

    st.markdown(
        '<div class="section-label">05 / COMMON PASSWORD DETECTION</div>',
        unsafe_allow_html=True
    )

    st.subheader("Common Password Risk")

    if result["common_password_detected"]:
        st.error(
            "Security warning: This password appears in the "
            "application's common-password list."
        )
    else:
        st.success(
            "No match found in the application's common-password list."
        )

    # ======================================
    # RECOMMENDATIONS
    # ======================================

    st.markdown(
        '<div class="section-label">06 / SECURITY IMPROVEMENT</div>',
        unsafe_allow_html=True
    )

    st.subheader("Security Recommendations")

    suggestions = result.get("suggestions", [])

    if suggestions:

        for suggestion in suggestions:
            st.warning(suggestion)

    else:
        st.success(
            "No additional recommendations were generated "
            "by the analysis engine."
        )

    # ======================================
    # PDF REPORT
    # ======================================

    st.divider()

    st.markdown(
        '<div class="section-label">07 / EXPORT CENTER</div>',
        unsafe_allow_html=True
    )

    st.subheader("Download Security Report")

    st.write(
        "Generate a PDF summary containing your password's "
        "strength, ZXCVBN score and entropy."
    )

    if st.button(
        "Generate PDF Report",
        type="primary",
        use_container_width=True
    ):

        try:
            report_result = {
                "strength": result["strength"],
                "score": result["score"],
                "entropy": entropy_result["entropy"]
            }

            pdf_path = generate_pdf_report(
                password="",
                result=report_result
            )

            with open(pdf_path, "rb") as file:
                st.session_state["pdf_report_data"] = file.read()

            st.success("Your security report is ready.")

        except Exception:
            st.error("Unable to generate the PDF report.")

    if "pdf_report_data" in st.session_state:

        st.download_button(
            label="Download PASSGUARD Security Report",
            data=st.session_state["pdf_report_data"],
            file_name="PASSGUARD_Security_Report.pdf",
            mime="application/pdf",
            use_container_width=True
        )


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="analyzer-footer">
    PASSGUARD · PASSWORD SECURITY ANALYZER
    <br><br>
    SECURE PASSWORDS. STRONGER DIGITAL PROTECTION.
</div>
""", unsafe_allow_html=True)
