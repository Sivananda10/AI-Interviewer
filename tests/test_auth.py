from pathlib import Path

import auth


def test_create_and_authenticate_account(tmp_path: Path, monkeypatch):
    monkeypatch.setattr(auth, "DATABASE_PATH", tmp_path / "users.db")

    created, message = auth.create_account("Alex Morgan", "Alex@Example.com", "secure123")
    assert created
    assert "successfully" in message

    success, account, login_message = auth.authenticate("alex@example.com", "secure123")
    assert success
    assert account["name"] == "Alex Morgan"
    assert account["email"] == "alex@example.com"
    assert login_message == "Login successful."


def test_duplicate_email_is_rejected(tmp_path: Path, monkeypatch):
    monkeypatch.setattr(auth, "DATABASE_PATH", tmp_path / "users.db")
    auth.create_account("First User", "first@example.com", "secure123")

    created, message = auth.create_account("Second User", "FIRST@example.com", "another123")
    assert not created
    assert "already exists" in message


def test_wrong_password_is_rejected(tmp_path: Path, monkeypatch):
    monkeypatch.setattr(auth, "DATABASE_PATH", tmp_path / "users.db")
    auth.create_account("Alex Morgan", "alex@example.com", "secure123")

    success, account, message = auth.authenticate("alex@example.com", "wrongpassword")
    assert not success
    assert account is None
    assert "Incorrect email or password" in message
