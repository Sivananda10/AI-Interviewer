import hashlib
import hmac
import os
import sqlite3
from pathlib import Path
from typing import Optional


DATABASE_PATH = Path(__file__).resolve().parent / "users.db"


def _connect() -> sqlite3.Connection:
    connection = sqlite3.connect(DATABASE_PATH)
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    return connection


def normalize_email(email: str) -> str:
    return email.strip().lower()


def _hash_password(password: str, salt: Optional[bytes] = None) -> str:
    salt = salt or os.urandom(32)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 240_000)
    return f"{salt.hex()}${digest.hex()}"


def _verify_password(password: str, stored_hash: str) -> bool:
    try:
        salt_hex, digest_hex = stored_hash.split("$", 1)
        expected = bytes.fromhex(digest_hex)
        actual = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            bytes.fromhex(salt_hex),
            240_000,
        )
        return hmac.compare_digest(actual, expected)
    except (ValueError, TypeError):
        return False


def create_account(name: str, email: str, password: str) -> tuple[bool, str]:
    name = name.strip()
    email = normalize_email(email)
    if len(name) < 2:
        return False, "Enter your full name."
    if "@" not in email or "." not in email:
        return False, "Enter a valid email address."
    if len(password) < 8:
        return False, "Password must contain at least 8 characters."

    try:
        with _connect() as connection:
            connection.execute(
                "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
                (name, email, _hash_password(password)),
            )
        return True, "Account created successfully."
    except sqlite3.IntegrityError:
        return False, "An account already exists with this email."
    except sqlite3.Error as exc:
        return False, f"Could not create account: {exc}"


def authenticate(email: str, password: str) -> tuple[bool, Optional[dict[str, str]], str]:
    email = normalize_email(email)
    if not email or not password:
        return False, None, "Enter both email and password."

    with _connect() as connection:
        row = connection.execute(
            "SELECT id, name, email, password_hash FROM users WHERE email = ?",
            (email,),
        ).fetchone()

    if row is None or not _verify_password(password, row[3]):
        return False, None, "Incorrect email or password."

    return True, {"id": str(row[0]), "name": row[1], "email": row[2]}, "Login successful."
