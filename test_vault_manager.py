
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


def test_add_and_retrieve_credential(temporary_vault):
    vault_manager.add_credential(
        "example.com",
        "testuser",
        "Secret123!",
        "MasterPassword123!",
        "Personal account"
    )

    results = vault_manager.get_credentials("MasterPassword123!")

    assert len(results) == 1
    assert results[0]["website"] == "example.com"
    assert results[0]["username"] == "testuser"
    assert results[0]["password"] == "Secret123!"


def test_wrong_master_password(temporary_vault):
    vault_manager.add_credential(
        "example.com",
        "user",
        "Secret123!",
        "MasterPassword123!"
    )

    with pytest.raises(ValueError):
        vault_manager.get_credentials("WrongMasterPassword!")


def test_empty_vault(temporary_vault):
    assert vault_manager.get_credentials("MasterPassword123!") == []


def test_uninitialized_vault_rejects_password(tmp_path, monkeypatch):
    monkeypatch.setattr(vault_manager, "VAULT_DIR", tmp_path)
    monkeypatch.setattr(
        vault_manager, "VAULT_FILE", tmp_path / "vault.json"
    )
    monkeypatch.setattr(
        vault_manager, "VAULT_META_FILE",
        tmp_path / "vault_meta.json"
    )

    with pytest.raises(ValueError):
        vault_manager.get_credentials("AnyPassword123!")
