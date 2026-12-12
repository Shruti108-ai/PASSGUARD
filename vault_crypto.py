
import os
import base64
import hashlib

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt


# ==========================================
# PASSGUARD VAULT CRYPTOGRAPHY
# ==========================================

KEY_LENGTH = 32
SALT_LENGTH = 16
NONCE_LENGTH = 12


def derive_key(master_password: str, salt: bytes) -> bytes:
    """
    Derive a secure encryption key from the master password.
    """

    if not master_password:
        raise ValueError("Master password cannot be empty.")

    kdf = Scrypt(
        salt=salt,
        length=KEY_LENGTH,
        n=2**14,
        r=8,
        p=1
    )

    return kdf.derive(master_password.encode("utf-8"))


def encrypt_data(data: str, master_password: str) -> dict:
    """
    Encrypt sensitive vault data using AES-256-GCM.
    """

    salt = os.urandom(SALT_LENGTH)
    nonce = os.urandom(NONCE_LENGTH)

    key = derive_key(master_password, salt)

    aesgcm = AESGCM(key)

    ciphertext = aesgcm.encrypt(
        nonce,
        data.encode("utf-8"),
        None
    )

    return {
        "salt": base64.b64encode(salt).decode("utf-8"),
        "nonce": base64.b64encode(nonce).decode("utf-8"),
        "ciphertext": base64.b64encode(ciphertext).decode("utf-8")
    }


def decrypt_data(encrypted_data: dict, master_password: str) -> str:
    """
    Decrypt vault data and verify its authenticity.
    """

    salt = base64.b64decode(encrypted_data["salt"])
    nonce = base64.b64decode(encrypted_data["nonce"])
    ciphertext = base64.b64decode(encrypted_data["ciphertext"])

    key = derive_key(master_password, salt)

    aesgcm = AESGCM(key)

    plaintext = aesgcm.decrypt(
        nonce,
        ciphertext,
        None
    )

    return plaintext.decode("utf-8")
