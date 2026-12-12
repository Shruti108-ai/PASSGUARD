
import streamlit as st


# ==========================================================
# PASSGUARD / SECURITY REPORTS
# ==========================================================

# ----------------------------------------------------------
# PAGE STYLING
# ----------------------------------------------------------

st.markdown("""

<style>

/* =========================================
   PASSGUARD - REPORTS DARK THEME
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

.report-hero {
    background: linear-gradient(120deg, #142b4d, #17213d);
    border: 1px solid #29466e;
    border-radius: 16px;
    padding: 35px;
    margin-bottom: 28px;
}

.section-label {
    color: #60a5fa;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-top: 28px;
    margin-bottom: 10px;
}

.section-title {
    color: #f1f5f9;
    font-size: 23px;
    font-weight: 800;
    margin-bottom: 18px;
}

/* METRICS */

.metric-card {
    background: #121e30;
    border: 1px solid #273b56;
    border-radius: 13px;
    padding: 22px;
    min-height: 135px;
}

.metric-name {
    color: #94a3b8;
    font-size: 11px;
    font-weight: 750;
    letter-spacing: 1.3px;
}

.metric-value {
    color: #f8fafc;
    font-size: 27px;
    font-weight: 850;
    margin-top: 12px;
}

.metric-caption {
    color: #60a5fa;
    font-size: 11px;
    margin-top: 5px;
}

/* REPORT CARD */

.report-card {
    background: #121e30;
    border: 1px solid #273b56;
    border-radius: 15px;
    padding: 25px;
    margin-top: 12px;
    margin-bottom: 18px;
}

.report-card-heading {
    color: #f1f5f9;
    font-size: 19px;
    font-weight: 800;
    margin-bottom: 8px;
}

.report-card-text {
    color: #9aabc2;
    font-size: 13px;
    line-height: 1.8;
}

.report-status {
    display: inline-block;
    color: #93c5fd;
    background: #172d49;
    border: 1px solid #345273;
    padding: 6px 12px;
    border-radius: 30px;
    font-size: 10px;
    font-weight: 850;
    letter-spacing: 1px;
    margin-top: 16px;
}

/* FEATURE CARDS */

.feature-card {
    background: #121e30;
    border: 1px solid #273b56;
    border-radius: 13px;
    padding: 20px;
    min-height: 170px;
    margin-bottom: 12px;
}

.feature-icon {
    font-size: 25px;
    margin-bottom: 12px;
}

.feature-title {
    color: #eaf1fb;
    font-size: 15px;
    font-weight: 750;
    margin-bottom: 7px;
}

.feature-description {
    color: #9aabc2;
    font-size: 12px;
    line-height: 1.7;
}

/* PRIVACY */

.privacy-panel {
    background: #112a35;
    border: 1px solid #24505a;
    border-radius: 15px;
    padding: 22px;
    margin-top: 20px;
}

.privacy-heading {
    color: #99f6e4;
    font-size: 16px;
    font-weight: 800;
    margin-bottom: 8px;
}

.privacy-text {
    color: #a5c8d0;
    font-size: 12px;
    line-height: 1.8;
}

/* BUTTONS */

div.stDownloadButton > button {
    width: 100%;
    min-height: 46px;
    border-radius: 9px;
    border: 1px solid #3b82f6;
    background: #1559b7;
    color: white;
    font-weight: 800;
}

div.stDownloadButton > button:hover {
    background: #1d4ed8;
    border-color: #60a5fa;
    color: white;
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

.pg-footer {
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
# SESSION REPORT DATA
# ==========================================================

report_data = st.session_state.get("pdf_report_data")

report_available = (
    isinstance(report_data, bytes)
    and len(report_data) > 0
)


# ==========================================================
# HERO
# ==========================================================

st.html("""
<div style="
    background: linear-gradient(115deg, #122343, #1d1c43);
    border: 1px solid #6384ff;
    border-radius: 22px;
    padding: 38px;
    margin-bottom: 30px;
">
    <div style="
        color: #7dd3fc;
        font-size: 11px;
        font-weight: bold;
        letter-spacing: 3px;
    ">
        PASSGUARD / SECURITY INTELLIGENCE
    </div>

    <h1 style="
        color: white;
        font-size: 38px;
        margin-top: 15px;
    ">
        Security Intelligence Center
    </h1>

    <p style="color: #a8b8d0; font-size: 14px;">
        Manage your password security assessments and reports.
    </p>
</div>
""")


# ==========================================================
# SYSTEM OVERVIEW
# ==========================================================

st.html("""
<div class="section-label">01 / SYSTEM OVERVIEW</div>
<div class="section-title">Report Dashboard</div>
""")

col1, col2, col3 = st.columns(3)

with col1:
    status_value = "READY" if report_available else "EMPTY"
    status_caption = (
        "PDF available for download"
        if report_available
        else "Awaiting analysis"
    )

    st.html(f"""
    <div class="metric-card">
        <div class="metric-name">REPORT STATUS</div>
        <div class="metric-value">{status_value}</div>
        <div class="metric-caption">{status_caption}</div>
    </div>
    """)

with col2:
    st.html("""
    <div class="metric-card">
        <div class="metric-name">REPORT FORMAT</div>
        <div class="metric-value">PDF</div>
        <div class="metric-caption">Portable document format</div>
    </div>
    """)

with col3:
    st.html("""
    <div class="metric-card">
        <div class="metric-name">STORAGE MODE</div>
        <div class="metric-value">SESSION</div>
        <div class="metric-caption">Temporary application session</div>
    </div>
    """)


# ==========================================================
# REPORT CENTER
# ==========================================================

st.html("""
<div class="section-label">02 / DOCUMENT MANAGEMENT</div>
<div class="section-title">Your Security Reports</div>
""")

if report_available:

    st.html("""
    <div class="report-card">
        <div style="font-size:32px;">📄</div>

        <div class="report-card-heading">
            PASSGUARD Security Assessment
        </div>

        <div class="report-card-text">
            Your password security assessment has been
            generated successfully. The report is available
            in this session for downloading.
        </div>

        <div class="report-status">
            ● DOCUMENT AVAILABLE
        </div>
    </div>
    """)

    st.download_button(
        label="⬇ DOWNLOAD SECURITY REPORT",
        data=report_data,
        file_name="PASSGUARD_Security_Report.pdf",
        mime="application/pdf",
        type="primary",
        use_container_width=True
    )

    st.caption(f"Report size: {len(report_data):,} bytes")

else:

    st.html("""
    <div class="report-card">
        <div style="font-size:32px;">📂</div>

        <div class="report-card-heading">
            No Security Report Generated
        </div>

        <div class="report-card-text">
            Your report workspace is ready.
            Navigate to the Password Analyzer, evaluate
            a password and generate a PDF report.
            It will automatically appear here.
        </div>

        <div class="report-status">
            ○ AWAITING DOCUMENT
        </div>
    </div>
    """)

    st.info("No report is stored in the current session.")


# ==========================================================
# REPORT COMPONENTS
# ==========================================================

st.html("""
<div class="section-label">03 / REPORT INTELLIGENCE</div>
<div class="section-title">Assessment Components</div>
""")

col1, col2, col3 = st.columns(3)

features = [
    (
        "🛡️",
        "Password Strength",
        "Strength classification and password assessment results."
    ),
    (
        "📊",
        "ZXCVBN Evaluation",
        "A score from the password analysis engine."
    ),
    (
        "🔍",
        "Security Insights",
        "Detailed information to help improve password security."
    )
]

for column, feature in zip([col1, col2, col3], features):
    icon, title, description = feature

    with column:
        st.html(f"""
        <div class="feature-card">
            <div class="feature-icon">{icon}</div>
            <div class="feature-title">{title}</div>
            <div class="feature-description">{description}</div>
        </div>
        """)


# ==========================================================
# PRIVACY AND DATA HANDLING
# ==========================================================

st.html("""
<div class="section-label">
    04 / PRIVACY AND DATA HANDLING
</div>

<div class="privacy-panel">
    <div class="privacy-heading">
        🔒 Privacy-First Report Handling
    </div>

    <div class="privacy-text">
        PASSGUARD keeps generated reports in the current
        application session. Reports are not permanently
        stored by this Reports page. Download your report
        if you need to retain a copy.

        Avoid including real account passwords in report content.
    </div>
</div>
""")


# ==========================================================
# FOOTER
# ==========================================================

st.html("""
<div class="pg-footer">
    PASSGUARD / SECURITY INTELLIGENCE CENTER
    <br><br>
    PRIVATE BY DESIGN • SECURITY THROUGH AWARENESS
</div>
""")
