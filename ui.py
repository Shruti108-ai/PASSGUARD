
import streamlit as st


def render_top_nav():
    """Render the shared PASSGUARD top navigation."""

    st.html("""
    <style>
    .pg-brand {
        font-size: 1.45rem;
        font-weight: 800;
        letter-spacing: -0.5px;
        color: var(--text-color);
        padding: 0.35rem 0;
    }

    .pg-brand span {
        color: var(--primary-color);
    }

    div[data-testid="stPageLink"] a {
        border-radius: 8px;
        font-weight: 600;
        text-decoration: none;
    }

    div[data-testid="stPageLink"] a:hover {
        background: var(--secondary-background-color);
    }

    .pg-nav-divider {
        border: 0;
        border-top: 1px solid var(--border-color);
        margin: 0.5rem 0 1.5rem 0;
    }
    </style>
    """)

    logo_col, home_col, analyzer_col, generator_col, reports_col, vault_col = (
        st.columns([1.8, 0.8, 1, 1, 0.9, 0.8])
    )

    with logo_col:
        st.html("""
        <div class="pg-brand">
            PASS<span>GUARD</span>
        </div>
        """)

    with home_col:
        st.page_link("app.py", label="Home", icon="🏠")

    with analyzer_col:
        st.page_link("pages/2_Analyzer.py", label="Analyzer", icon="🔍")

    with generator_col:
        st.page_link("pages/3_Generator.py", label="Generator", icon="🔑")

    with reports_col:
        st.page_link("pages/4_Reports.py", label="Reports", icon="📊")

    with vault_col:
        st.page_link("pages/7_Vault.py", label="Vault", icon="🔐")

    st.html('<hr class="pg-nav-divider">')
