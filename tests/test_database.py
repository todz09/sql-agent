import pytest
from sqlalchemy import text
from app.database.engine import get_engine, get_table_names, get_schema, run_select
from app.database.safety import safety_error
from app.database.seeder import seed


@pytest.fixture(scope="module")
def engine():
    """Use a fresh in-memory DB for all database tests."""
    from sqlalchemy import create_engine
    eng = create_engine("sqlite:///:memory:", echo=False)
    seed_in_memory(eng)
    return eng


def seed_in_memory(eng):
    """Seed the in-memory engine directly."""
    from app.database.seeder import DDL, DATA
    with eng.begin() as conn:
        for ddl in DDL:
            conn.execute(text(ddl))
        for table, rows in DATA.items():
            for row in rows:
                placeholders = ", ".join(f":v{i}" for i in range(len(row)))
                params = {f"v{i}": v for i, v in enumerate(row)}
                conn.execute(text(f"INSERT INTO {table} VALUES ({placeholders})"), params)


# --- safety layer ---

def test_safety_allows_select():
    assert safety_error("SELECT * FROM employees") is None

def test_safety_blocks_non_select():
    assert safety_error("INSERT INTO employees VALUES (1)") is not None

def test_safety_blocks_drop():
    assert safety_error("DROP TABLE employees") is not None

def test_safety_blocks_delete():
    assert safety_error("DELETE FROM employees") is not None

def test_safety_blocks_update():
    assert safety_error("UPDATE employees SET name='x'") is not None

def test_safety_case_insensitive():
    assert safety_error("drop table employees") is not None


# --- engine ---

def test_get_table_names(engine):
    tables = get_table_names(engine)
    assert "employees" in tables
    assert "departments" in tables
    assert "projects" in tables
    assert "salaries" in tables
    assert "project_assignments" in tables

def test_get_schema_returns_ddl(engine):
    schema = get_schema(engine, "employees")
    assert "CREATE TABLE" in schema.upper()
    assert "employees" in schema.lower()

def test_get_schema_unknown_table(engine):
    result = get_schema(engine, "nonexistent")
    assert "not found" in result.lower()

def test_run_select_basic(engine):
    result = run_select(engine, "SELECT * FROM departments", max_rows=100)
    assert "Engineering" in result
    assert "Marketing" in result

def test_run_select_returns_headers(engine):
    result = run_select(engine, "SELECT id, name FROM employees LIMIT 1", max_rows=100)
    assert "id" in result
    assert "name" in result

def test_run_select_empty_result(engine):
    result = run_select(engine, "SELECT * FROM employees WHERE id = 9999", max_rows=100)
    assert "0 rows" in result

def test_run_select_blocks_insert(engine):
    result = run_select(engine, "INSERT INTO departments VALUES (99,'X','Y',0)", max_rows=100)
    assert "ERROR" in result

def test_run_select_respects_max_rows(engine):
    result = run_select(engine, "SELECT * FROM employees", max_rows=3)
    assert "showing first 3 rows" in result