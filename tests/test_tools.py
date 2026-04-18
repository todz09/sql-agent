import pytest
from unittest.mock import patch, MagicMock


# --- list_tables ---

def test_list_tables_returns_table_names():
    with patch("app.tools.schema_tools._engine") as mock_engine:
        with patch("app.tools.schema_tools.get_table_names", return_value=["employees", "departments"]):
            from app.tools.schema_tools import list_tables
            result = list_tables.invoke("")
            assert "employees" in result
            assert "departments" in result

def test_list_tables_empty_db():
    with patch("app.tools.schema_tools.get_table_names", return_value=[]):
        from app.tools.schema_tools import list_tables
        result = list_tables.invoke("")
        assert "No tables found" in result


# --- get_table_schema ---

def test_get_table_schema_returns_ddl():
    mock_ddl = "CREATE TABLE employees (id INTEGER PRIMARY KEY, name TEXT)"
    with patch("app.tools.schema_tools.get_schema", return_value=mock_ddl):
        from app.tools.schema_tools import get_table_schema
        result = get_table_schema.invoke("employees")
        assert "CREATE TABLE" in result
        assert "employees" in result

def test_get_table_schema_unknown_table():
    with patch("app.tools.schema_tools.get_schema", return_value="Table 'xyz' not found."):
        from app.tools.schema_tools import get_table_schema
        result = get_table_schema.invoke("xyz")
        assert "not found" in result.lower()

def test_get_table_schema_strips_whitespace():
    mock_ddl = "CREATE TABLE employees (id INTEGER PRIMARY KEY)"
    with patch("app.tools.schema_tools.get_schema", return_value=mock_ddl) as mock_get:
        from app.tools.schema_tools import get_table_schema
        get_table_schema.invoke("  employees  ")
        mock_get.assert_called_once_with(pytest.approx, "employees")


# --- run_sql_query ---

def test_run_sql_query_valid_select():
    mock_result = "id | name\n---\n1 | Alice"
    with patch("app.tools.query_tools.run_select", return_value=mock_result):
        from app.tools.query_tools import run_sql_query
        result = run_sql_query.invoke("SELECT * FROM employees")
        assert "Alice" in result

def test_run_sql_query_blocked_insert():
    with patch("app.tools.query_tools.run_select", return_value="ERROR: Only SELECT queries are permitted."):
        from app.tools.query_tools import run_sql_query
        result = run_sql_query.invoke("INSERT INTO employees VALUES (1)")
        assert "ERROR" in result

def test_run_sql_query_returns_string():
    with patch("app.tools.query_tools.run_select", return_value="id | name\n1 | Bob"):
        from app.tools.query_tools import run_sql_query
        result = run_sql_query.invoke("SELECT id, name FROM employees LIMIT 1")
        assert isinstance(result, str)