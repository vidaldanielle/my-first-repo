import os
from pathlib import Path
from urllib.parse import urlparse

import psycopg
import pytest
from dotenv import load_dotenv
from fastapi.testclient import TestClient
from psycopg.rows import dict_row

from main import app

load_dotenv()

SCHEMA_FILE = Path(__file__).resolve().parents[3] / "database" / "schema.sql"


@pytest.fixture(scope="session")
def test_database_url():
    url = os.getenv("TEST_DATABASE_URL")
    if not url:
        pytest.exit("TEST_DATABASE_URL is not set. Check backend/.env", returncode=2)

    database_name = urlparse(url).path.lstrip("/")
    if not database_name.endswith("_test"):
        pytest.exit(
            f"Refusing to run: '{database_name}' is not a test database.",
            returncode=2,
        )
    return url


@pytest.fixture(scope="session", autouse=True)
def create_schema(test_database_url):
    schema_sql = SCHEMA_FILE.read_text(encoding="utf-8")
    with psycopg.connect(test_database_url) as conn:
        conn.execute(schema_sql)


@pytest.fixture(autouse=True)
def use_test_database(monkeypatch, test_database_url):
    monkeypatch.setenv("DATABASE_URL", test_database_url)


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def known_policy(test_database_url):
    insert_sql = """
        INSERT INTO policies (title, category, effective_date)
        VALUES (%s, %s, %s)
        RETURNING id, title, category, effective_date
    """
    with psycopg.connect(test_database_url, row_factory=dict_row) as conn:
        policy = conn.execute(
            insert_sql,
            ("Zebra Quarterly Review Policy", "Testing", "2024-01-01"),
        ).fetchone()

    yield policy

    with psycopg.connect(test_database_url) as conn:
        conn.execute("DELETE FROM policies WHERE id = %s", (policy["id"],))

@pytest.fixture
def two_leave_policies(test_database_url):
    insert_sql = """
        INSERT INTO policies (title, category, effective_date)
        VALUES (%s, %s, %s)
        RETURNING id, title, category
    """
    with psycopg.connect(test_database_url, row_factory=dict_row) as conn:
        first = conn.execute(
            insert_sql, ("Alpha Leave Policy", "Leave", "2024-01-01")
        ).fetchone()
        second = conn.execute(
            insert_sql, ("Beta Leave Policy", "Leave", "2024-02-01")
        ).fetchone()

    yield [first, second]

    with psycopg.connect(test_database_url) as conn:
        for policy in (first, second):
            conn.execute("DELETE FROM policies WHERE id = %s", (policy["id"],))