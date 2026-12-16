
import json
import os
from pathlib import Path

import vault_auth
from vault_crypto import encrypt_data, decrypt_data


# ==========================================================
# VAULT CONFIGURATION
# ==========================================================
VAULT_DIR = Path(os.getenv("PASSGUARD_DATA_DIR", "vault_data"))
VAULT_FILE = VAULT_DIR / "vault.json"
VAULT_META_FILE = VAULT_DIR / "vault_meta.json"
   


# ==========================================================
# VAULT STORAGE
# ==========================================================

def initialize_vault():
    """Create the vault directory if it does not exist."""
    VAULT_DIR.mkdir(parents=True, exist_ok=True)


def configure_auth_paths():
    """Keep authentication storage aligned with vault storage."""
    vault_auth.VAULT_DIR = VAULT_DIR
    vault_auth.VAULT_META_FILE = VAULT_META_FILE


def setup_master_password(master_password, confirmation):
    """Register the vault's master password."""
    initialize_vault()
    configure_auth_paths()

    return vault_auth.setup_master_password(
        master_password,
        confirmation
    )


def verify_master_password(master_password):
    """Verify the password against the persistent encrypted verifier."""
    configure_auth_paths()

    if not vault_auth.verify_master_password(master_password):
        raise ValueError("Incorrect master password or vault not initialized.")

    return True


def load_vault():
    """Load encrypted vault records."""
    initialize_vault()

    if not VAULT_FILE.exists():
        return []

    with open(VAULT_FILE, "r", encoding="utf-8") as file:
        records = json.load(file)

    if not isinstance(records, list):
        raise ValueError("Invalid vault data.")

    return records


def save_vault(records):
    """Save encrypted records using an atomic replacement."""
    initialize_vault()

    temporary_file = VAULT_FILE.with_suffix(".tmp")

    try:
        with open(temporary_file, "w", encoding="utf-8") as file:
            json.dump(records, file, indent=4)
            file.flush()
            os.fsync(file.fileno())

        os.replace(temporary_file, VAULT_FILE)

    finally:
        if temporary_file.exists():
            temporary_file.unlink()


# ==========================================================
# ADD CREDENTIAL
# ==========================================================

def add_credential(
    website,
    username,
    password,
    master_password,
    notes=""
):
    """Authenticate, encrypt, and add a credential."""

    if not all([website, username, password, master_password]):
        raise ValueError("Required credential fields cannot be empty.")

    verify_master_password(master_password)

    records = load_vault()

    credential = {
        "website": website,
        "username": username,
        "password": password,
        "notes": notes
    }

    encrypted = encrypt_data(
        json.dumps(credential),
        master_password
    )

    records.append(encrypted)
    save_vault(records)

    return True


# ==========================================================
# RETRIEVE CREDENTIALS
# ==========================================================

def get_credentials(master_password):
    """Authenticate and decrypt saved credentials."""

    verify_master_password(master_password)

    records = load_vault()
    credentials = []

    for record in records:
        decrypted = decrypt_data(record, master_password)
        credentials.append(json.loads(decrypted))

    return credentials


# ==========================================================
# EDIT CREDENTIAL
# ==========================================================

def edit_credential(
    index,
    website,
    username,
    password,
    master_password,
    notes=""
):
    """Authenticate and update an encrypted credential."""

    verify_master_password(master_password)

    records = load_vault()

    if not isinstance(index, int) or isinstance(index, bool):
        raise IndexError("Credential not found.")

    if not 0 <= index < len(records):
        raise IndexError("Credential not found.")

    if not all([website, username, password]):
        raise ValueError("Required credential fields cannot be empty.")

    credential = {
        "website": website,
        "username": username,
        "password": password,
        "notes": notes
    }

    encrypted = encrypt_data(
        json.dumps(credential),
        master_password
    )

    records[index] = encrypted
    save_vault(records)

    return True


# ==========================================================
# DELETE CREDENTIAL
# ==========================================================

def delete_credential(index, master_password):
    """Authenticate before deleting a credential."""

    verify_master_password(master_password)

    records = load_vault()

    if not isinstance(index, int) or isinstance(index, bool):
        raise IndexError("Credential not found.")

    if not 0 <= index < len(records):
        raise IndexError("Credential not found.")

    del records[index]
    save_vault(records)

    return True
