
import json
import os
import hmac
from pathlib import Path

from vault_crypto import encrypt_data, decrypt_data

VAULT_DIR = Path("vault_data")
VAULT_META_FILE = VAULT_DIR / "vault_meta.json"

VERIFICATION_TOKEN = "PASSGUARD_MASTER_PASSWORD_VERIFIED_V1"


def has_master_password():
    """Check whether a master-password verifier exists."""
    return VAULT_META_FILE.exists()


def setup_master_password(master_password, confirmation):
    """Create an encrypted verifier for the master password."""

    if not master_password:
        raise ValueError("Master password cannot be empty.")

    if master_password != confirmation:
        raise ValueError("Master passwords do not match.")

    if has_master_password():
        raise FileExistsError("Master password is already configured.")

    VAULT_DIR.mkdir(parents=True, exist_ok=True)

    encrypted_verifier = encrypt_data(
        VERIFICATION_TOKEN,
        master_password
    )

    metadata = {
        "version": 1,
        "verifier": encrypted_verifier
    }

    temporary_file = VAULT_META_FILE.with_suffix(".tmp")

    try:
        with open(temporary_file, "w", encoding="utf-8") as file:
            json.dump(metadata, file, indent=4)
            file.flush()
            os.fsync(file.fileno())

        os.replace(temporary_file, VAULT_META_FILE)

    finally:
        if temporary_file.exists():
            temporary_file.unlink()

    return True


def verify_master_password(master_password):
    """Verify a password using the encrypted verifier."""

    if not master_password or not has_master_password():
        return False

    try:
        with open(VAULT_META_FILE, "r", encoding="utf-8") as file:
            metadata = json.load(file)

        if metadata.get("version") != 1:
            return False

        decrypted_token = decrypt_data(
            metadata["verifier"],
            master_password
        )

        return hmac.compare_digest(
            decrypted_token,
            VERIFICATION_TOKEN
        )

    except (ValueError, KeyError, TypeError, OSError):
        return False
    except Exception:
        return False
