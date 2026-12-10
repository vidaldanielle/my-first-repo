import psycopg
from db import get_connection

@app.get("/health/db")
def health_db():
    try:
        with get_connection() as conn:
            conn.execute("SELECT 1")
    except psycopg.Error:
        raise HTTPException(status_code=503, detail="Database unavailable")
    return {"database": "ok"}