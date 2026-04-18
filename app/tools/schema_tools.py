from langchain.tools import tool
from app.database.engine import get_engine, get_table_names, get_schema

_engine = get_engine()

@tool
def list_tables(dummy_input: str = "") -> str:
    """
    List all tables in the database.
    Use this first to understand what data is available before writing any SQL.
    Input: ignored (pass empty string).
    """
    tables = get_table_names(_engine)
    if not tables:
        return "No tables found in the database."
    return "Tables in database:\n" + "\n".join(f"  - {t}" for t in tables)

@tool
def get_table_schema(table_name: str) -> str:
    """
    Get the CREATE TABLE schema (DDL) for a specific table.
    Always call this before writing SQL so you know the exact column names and types.
    Input: exact table name (string).
    """
    return get_schema(_engine, table_name.strip())