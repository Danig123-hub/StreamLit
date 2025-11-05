import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))


import pytest
from src.auth import authenticate
from src.db import init_db, seed_user

@pytest.fixture
def db_path(tmp_path):
    db = tmp_path / "test_auth.db"
    init_db(db)
    seed_user(db, "testuser", "secret123")
    return db

def test_auth_success(db_path):
    ok, user = authenticate(db_path, "testuser", "secret123")
    assert ok is True
    assert user['username'] == "testuser"

def test_auth_wrong_password(db_path):
    ok, msg = authenticate(db_path, "testuser", "wrongpass")
    assert ok is False
    assert "Invalid" in msg

def test_auth_missing_fields(db_path):
    ok, msg = authenticate(db_path, "", "")
    assert ok is False
    assert "required" in msg

