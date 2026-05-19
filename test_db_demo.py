import pytest


pytestmark = pytest.mark.db


def test_insert_and_verify(db_client):
    with db_client.cursor() as cur:
        cur.execute("INSERT INTO users (username, status) VALUES (%s, %s)", ("pytest_user", 1))
        new_id = cur.lastrowid
    db_client.commit()

    with db_client.cursor() as cur:
        cur.execute("SELECT username, status FROM users WHERE id = %s", (new_id,))
        row = cur.fetchone()
        assert row["username"] == "pytest_user"
        assert row["status"] == 1
