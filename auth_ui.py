
import streamlit as st

import vault_auth
import vault_manager


def render_auth_screen():
    """Display first-time setup or master-password login."""
    if st.session_state.get("vault_unlocked", False):
        return True

    st.markdown("""
    <style>
    .auth-container {
        max-width: 650px;
        margin: 55px auto 20px auto;
        padding: 35px;
        background: #142137;
        border: 1px solid #293B57;
        border-radius: 18px;
    }

    .auth-label {
        color: #60A5FA;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 2px;
    }

    .auth-title {
        color: #F8FAFC;
        font-size: 32px;
        font-weight: 750;
        margin-top: 15px;
    }

    .auth-description {
        color: #A8B5C8;
        font-size: 15px;
        line-height: 1.7;
        margin-bottom: 25px;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="auth-container">'
        '<div class="auth-label">PASSGUARD / SECURE ACCESS</div>'
        '<div class="auth-title">Your Vault. Your Control.</div>'
        '<div class="auth-description">'
        'Protect your digital credentials with your personal '
        'master password.'
        '</div></div>',
        unsafe_allow_html=True
    )

    is_configured = vault_auth.has_master_password()

    if not is_configured:

        st.subheader("Create Your Master Password")

        st.info(
            "This is your first-time setup. Choose a strong "
            "master password of at least 12 characters."
        )

        with st.form("master_password_setup"):

            master_password = st.text_input(
                "Create master password",
                type="password"
            )

            confirmation = st.text_input(
                "Confirm master password",
                type="password"
            )

            submitted = st.form_submit_button(
                "Create Secure Vault",
                use_container_width=True
            )

            if submitted:

                if len(master_password) < 12:
                    st.error(
                        "Master password must contain at least "
                        "12 characters."
                    )

                elif master_password != confirmation:
                    st.error("Master passwords do not match.")

                else:
                    try:
                        vault_manager.setup_master_password(
                            master_password,
                            confirmation
                        )

                        st.session_state["vault_master_password"] = (
                            master_password
                        )

                        st.session_state["vault_unlocked"] = True

                        st.success("Your secure vault is initialized.")
                        st.rerun()

                    except Exception:
                        st.error(
                            "Unable to initialize the vault. "
                            "Please try again."
                        )

        st.caption(
            "Important: Your master password cannot be recovered "
            "if you forget it. There is no password reset mechanism."
        )

    else:

        st.subheader("Unlock Your Vault")

        with st.form("master_password_login"):

            master_password = st.text_input(
                "Master password",
                type="password"
            )

            submitted = st.form_submit_button(
                "Unlock PASSGUARD",
                use_container_width=True
            )

            if submitted:

                try:
                    vault_manager.verify_master_password(
                        master_password
                    )

                    st.session_state["vault_master_password"] = (
                        master_password
                    )

                    st.session_state["vault_unlocked"] = True

                    st.success("Vault unlocked successfully.")
                    st.rerun()

                except ValueError:
                    st.error("Incorrect master password.")

    return st.session_state.get("vault_unlocked", False)
