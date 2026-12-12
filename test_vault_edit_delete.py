
import pytest
import vault_manager


@pytest.fixture
def temporary_vault(tmp_path, monkeypatch):
    monkeypatch.setattr(vault_manager, "VAULT_DIR", tmp_path)
    monkeypatch.setattr(
        vault_manager, "VAULT_FILE", tmp_path / "vault.json"
    )
    monkeypatch.setattr(
        vault_manager, "VAULT_META_FILE",
        tmp_path / "vault_meta.json"
    )

    vault_manager.setup_master_password(
        "MasterPassword123!",
        "MasterPassword123!"
    )

    vault_manager.add_credential(
        "example.com",
        "olduser",
        "OldPassword123!",
        "MasterPassword123!",
        "Old notes"
    )


def test_edit_credential(temporary_vault):
    vault_manager.edit_credential(
        0,
        "google.com",
        "newuser",
        "NewPassword456!",
        "MasterPassword123!",
        "Updated notes"
    )

    result = vault_manager.get_credentials("MasterPassword123!")

    assert result[0]["website"] == "google.com"
    assert result[0]["username"] == "newuser"
    assert result[0]["password"] == "NewPassword456!"
    assert result[0]["notes"] == "Updated notes"


def test_delete_credential(temporary_vault):
    vault_manager.delete_credential(0, "MasterPassword123!")

    result = vault_manager.get_credentials("MasterPassword123!")

    assert len(result) == 0


def test_invalid_edit_index(temporary_vault):
    with pytest.raises(IndexError):
        vault_manager.edit_credential(
            5,
            "google.com",
            "user",
            "password",
            "MasterPassword123!"
        )


def test_invalid_delete_index(temporary_vault):
    with pytest.raises(IndexError):
        vault_manager.delete_credential(
            5,
            "MasterPassword123!"
        )


def test_edit_with_wrong_master_password(temporary_vault):
    with pytest.raises(ValueError):
        vault_manager.edit_credential(
            0,
            "google.com",
            "newuser",
            "NewPassword456!",
            "WrongMasterPassword!"
        )


def test_delete_with_wrong_master_password(temporary_vault):
    with pytest.raises(ValueError):
        vault_manager.delete_credential(
            0,
            "WrongMasterPassword!"
        )

    result = vault_manager.get_credentials("MasterPassword123!")
    assert len(result) == 1
