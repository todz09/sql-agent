from langchain.tools import tool
from app.database.engine import get_engine, run_select
from app.config import MAX_ROWS

_engine = get_engine()

@tool
def run_sql_query(query: str) -> str:
    """
    Execute a read-only SQL SELECT query against the database and return results.
    IMPORTANT:
    - Only SELECT statements are allowed.
    - Never use DROP, DELETE, INSERT, UPDATE, ALTER, TRUNCATE, or CREATE.
    - Always inspect the schema with get_table_schema before writing queries.
    - Limit rows with LIMIT when exploring data.
    Input: a valid SQLite SELECT statement.
    """
    return run_select(_engine, query, MAX_ROWS)