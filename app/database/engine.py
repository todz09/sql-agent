import os
from sqlalchemy import create_engine, text, inspect
from app.config import DB_PATH

def get_engine():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    return create_engine(f"sqlite:///{DB_PATH}", echo=False)

def get_table_names(engine) -> list[str]:
    inspector = inspect(engine)
    return inspector.get_table_names()

def get_schema(engine, table_name: str) -> str:
    with engine.connect() as conn:
        result = conn.execute(
            text("SELECT sql FROM sqlite_master WHERE type='table' AND name=:t"),
            {"t": table_name}
        )
        row = result.fetchone()
        return row[0] if row else f"Table '{table_name}' not found."

def run_select(engine, query: str, max_rows: int = 100) -> str:
    from app.database.safety import safety_error
    q = query.strip()
    err = safety_error(q)
    if err:
        return err
    try:
        with engine.connect() as conn:
            result = conn.execute(text(q))
            rows = result.fetchmany(max_rows)
            if not rows:
                return "Query returned 0 rows."
            cols = list(result.keys())
            lines = [" | ".join(cols)]
            lines.append("-" * len(lines[0]))
            for row in rows:
                lines.append(" | ".join(str(v) for v in row))
            if len(rows) == max_rows:
                lines.append(f"... (showing first {max_rows} rows)")
            return "\n".join(lines)
    except Exception as e:
        return f"SQL ERROR: {e}"