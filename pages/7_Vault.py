
import streamlit as st
import vault_manager

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.title("🔐 Password Vault")

st.caption("PASSGUARD / ENCRYPTED CREDENTIAL MANAGEMENT")

st.write(
    "Securely store, manage and organize your digital credentials."
)

# ==========================================
# DARK THEME
# ==========================================

st.markdown("""
<style>
.stApp,
[data-testid="stAppViewContainer"] {
    background: #0b1220;
    color: #e5edf8;
}

[data-testid="stHeader"] {
    background: rgba(11, 18, 32, 0.95);
}

[data-testid="stSidebar"] {
    background: #0e1929;
    border-right: 1px solid #24344a;
}

[data-testid="stSidebar"] * {
    color: #d7e2f0;
}

.block-container {
    max-width: 1400px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, h4 {
    color: #f1f5f9 !important;
}

p, label, .stMarkdown {
    color: #b8c7da;
}

[data-testid="stMetric"],
[data-testid="stVerticalBlockBorderWrapper"],
[data-testid="stExpander"] {
    background: #121e30;
    border: 1px solid #273b56;
    border-radius: 12px;
}

[data-testid="stMetric"] {
    padding: 18px;
}

[data-testid="stMetricValue"] {
    color: #60a5fa !important;
}

.stTextInput input,
.stTextArea textarea {
    background: #101b2b;
    color: #e5edf8;
    border: 1px solid #344b68;
    border-radius: 8px;
}

.stButton > button,
.stFormSubmitButton > button {
    background: #2563eb;
    color: white;
    border: 1px solid #3b82f6;
    border-radius: 8px;
    font-weight: 600;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #1d4ed8;
    color: white;
}

[data-testid="stAlert"] {
    background: #14243a;
    border: 1px solid #2d496b;
    border-radius: 10px;
}

hr {
    border-color: #273b56;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

st.divider()

# ==========================================
# AUTHENTICATION CHECK
# ==========================================

if not st.session_state.get("vault_unlocked", False):
    st.warning("Unlock PASSGUARD to access your vault.")
    st.stop()

master_password = st.session_state.get("vault_master_password")

if not master_password:
    st.error("Vault authentication session is unavailable.")
    st.stop()

# ==========================================
# LOAD VAULT
# ==========================================

try:
    credentials = vault_manager.get_credentials(master_password)

    if credentials is None:
        credentials = []

except Exception as e:
    st.error("Unable to load your encrypted vault.")
    st.exception(e)
    st.stop()

# ==========================================
# VAULT OVERVIEW
# ==========================================

st.markdown("### Your Security Overview")

col1, col2 = st.columns(2)

with col1:
    st.metric("Saved Credentials", len(credentials))

with col2:
    st.metric("Vault Status", "Unlocked")

st.divider()

# ==========================================
# ADD NEW CREDENTIAL
# ==========================================

st.subheader("＋ Add New Credential")

with st.form("add_credential_form", clear_on_submit=True):

    website = st.text_input(
        "Website / Application",
        placeholder="e.g. github.com"
    )

    username = st.text_input(
        "Username / Email",
        placeholder="Enter your username"
    )

    password = st.text_input(
        "Password",
        type="password",
        placeholder="Enter your password"
    )

    notes = st.text_area(
        "Notes (Optional)",
        placeholder="Additional information"
    )

    submitted = st.form_submit_button(
        "Save Credential",
        use_container_width=True
    )

    if submitted:

        if not all([website.strip(), username.strip(), password]):
            st.error("Please complete all required fields.")

        else:
            try:
                vault_manager.add_credential(
                    website.strip(),
                    username.strip(),
                    password,
                    master_password,
                    notes.strip()
                )

                st.success("Credential encrypted and saved successfully.")
                st.rerun()

            except Exception as e:
                st.error("Unable to save this credential.")
                st.exception(e)

# ==========================================
# SAVED CREDENTIALS
# ==========================================

st.divider()
st.subheader("Your Saved Credentials")

if not credentials:

    st.info(
        "Your vault is currently empty. "
        "Add your first credential above."
    )

else:

    search_query = st.text_input(
        "Search Credentials",
        placeholder="Search by website or username"
    )

    filtered_credentials = [
        (index, item)
        for index, item in enumerate(credentials)
        if search_query.lower() in item["website"].lower()
        or search_query.lower() in item["username"].lower()
    ]

    if not filtered_credentials:

        st.warning("No matching credentials found.")

    else:

        for index, credential in filtered_credentials:

            with st.expander(
                f"🌐 {credential['website']} | {credential['username']}"
            ):

                st.text_input(
                    "Website",
                    value=credential["website"],
                    disabled=True,
                    key=f"website_{index}"
                )

                st.text_input(
                    "Username",
                    value=credential["username"],
                    disabled=True,
                    key=f"username_{index}"
                )

                st.text_input(
                    "Password",
                    value=credential["password"],
                    type="password",
                    disabled=True,
                    key=f"password_{index}"
                )

                if credential.get("notes"):
                    st.write("**Notes:**")
                    st.write(credential["notes"])

# ==========================================
# PRIVACY NOTICE
# ==========================================

st.divider()

st.caption(
    "🔒 PASSGUARD uses AES-GCM encryption for saved credentials. "
    "Credentials are decrypted when the unlocked vault loads them."
)
