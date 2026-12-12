
import pytest

from vault_crypto import encrypt_data, decrypt_data


def test_encrypt_decrypt():
    password = "MyMasterPassword!2026"
    original = "Email: example@gmail.com"

    encrypted = encrypt_data(original, password)
    decrypted = decrypt_data(encrypted, password)

    assert decrypted == original


def test_wrong_password():
    encrypted = encrypt_data(
        "Sensitive information",
        "CorrectPassword123!"
    )

    with pytest.raises(Exception):
        decrypt_data(encrypted, "WrongPassword123!")


def test_encrypted_data_is_not_plaintext():
    original = "MySecretPassword123!"

    encrypted = encrypt_data(
        original,
        "MasterPassword123!"
    )

    assert original not in str(encrypted)


def test_empty_master_password():
    with pytest.raises(ValueError):
        encrypt_data("Secret", "")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

