from db import get_connection
from fastapi import Query

def search_policies_db(keyword: str = "", category: str | None = None):
    pattern = f"%{keyword.strip()}%"

    query = """
        SELECT id, title, category, effective_date
        FROM policies
        WHERE (title ILIKE %s OR category ILIKE %s)
    """
    params = [pattern, pattern]

    if category:
        query += " AND LOWER(category) = LOWER(%s)"
        params.append(category)

    query += " ORDER BY id"

    with get_connection() as conn:
        return conn.execute(query, params).fetchall()


def get_policy_db(policy_id: int):
    query = """
        SELECT id, title, category, effective_date
        FROM policies
        WHERE id = %s
    """
    with get_connection() as conn:
        return conn.execute(query, (policy_id,)).fetchone()

def list_policies(q: str = "", category: str | None = None, limit: int = Query(50, ge=1, le=100)):
    return search_policies_db(q, category, limit)