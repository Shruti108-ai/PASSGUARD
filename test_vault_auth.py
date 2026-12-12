
import pytest
import vault_auth


@pytest.fixture
def temporary_auth_file(tmp_path, monkeypatch):
    monkeypatch.setattr(vault_auth, "VAULT_DIR", tmp_path)
    monkeypatch.setattr(
        vault_auth,
        "VAULT_META_FILE",
        tmp_path / "vault_meta.json"
    )


def test_setup_master_password(temporary_auth_file):
    result = vault_auth.setup_master_password(
        "MasterPassword123!",
        "MasterPassword123!"
    )

    assert result is True
    assert vault_auth.has_master_password()


def test_verify_correct_master_password(temporary_auth_file):
    vault_auth.setup_master_password(
        "MasterPassword123!",
        "MasterPassword123!"
    )

    assert vault_auth.verify_master_password(
        "MasterPassword123!"
    ) is True


def test_reject_wrong_master_password(temporary_auth_file):
    vault_auth.setup_master_password(
        "MasterPassword123!",
        "MasterPassword123!"
    )

    assert vault_auth.verify_master_password(
        "WrongPassword123!"
    ) is False


def test_reject_empty_master_password(temporary_auth_file):
    with pytest.raises(ValueError):
        vault_auth.setup_master_password("", "")


def test_reject_password_mismatch(temporary_auth_file):
    with pytest.raises(ValueError):
        vault_auth.setup_master_password(
            "MasterPassword123!",
            "DifferentPassword123!"
        )


def test_reject_duplicate_setup(temporary_auth_file):
    vault_auth.setup_master_password(
        "MasterPassword123!",
        "MasterPassword123!"
    )

    with pytest.raises(FileExistsError):
        vault_auth.setup_master_password(
            "AnotherPassword123!",
            "AnotherPassword123!"
        )


def test_no_master_password_configured(temporary_auth_file):
    assert vault_auth.has_master_password() is False
    assert vault_auth.verify_master_password(
        "AnyPassword123!"
    ) is False
