"""
Run once: python seed_db.py
Creates data/company.db with employees, departments, projects, salaries.
"""
from sqlalchemy import text
from app.database.engine import get_engine
DDL = [
    """
    CREATE TABLE IF NOT EXISTS departments (
        id       INTEGER PRIMARY KEY,
        name     TEXT NOT NULL,
        location TEXT NOT NULL,
        budget   REAL NOT NULL
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS employees (
        id            INTEGER PRIMARY KEY,
        name          TEXT NOT NULL,
        email         TEXT UNIQUE NOT NULL,
        department_id INTEGER REFERENCES departments(id),
        role          TEXT NOT NULL,
        hire_date     TEXT NOT NULL,
        is_active     INTEGER DEFAULT 1
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS projects (
        id          INTEGER PRIMARY KEY,
        name        TEXT NOT NULL,
        dept_id     INTEGER REFERENCES departments(id),
        start_date  TEXT NOT NULL,
        end_date    TEXT,
        status      TEXT NOT NULL CHECK(status IN ('active','completed','on_hold')),
        budget      REAL NOT NULL
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS salaries (
        id          INTEGER PRIMARY KEY,
        employee_id INTEGER REFERENCES employees(id),
        amount      REAL NOT NULL,
        effective   TEXT NOT NULL
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS project_assignments (
        project_id  INTEGER REFERENCES projects(id),
        employee_id INTEGER REFERENCES employees(id),
        role        TEXT NOT NULL,
        PRIMARY KEY (project_id, employee_id)
    )
    """,
]

DATA = {
    "departments": [
        (1, "Engineering",  "San Francisco", 2_500_000),
        (2, "Marketing",    "New York",       800_000),
        (3, "Data Science", "Remote",       1_200_000),
        (4, "HR",           "Chicago",        400_000),
    ],
    "employees": [
        (1,  "Alice Chen",     "alice@corp.com",   1, "Staff Engineer",      "2019-03-12", 1),
        (2,  "Bob Patel",      "bob@corp.com",     1, "Senior Engineer",     "2020-07-01", 1),
        (3,  "Carol Lin",      "carol@corp.com",   3, "ML Engineer",         "2021-01-15", 1),
        (4,  "David Kim",      "david@corp.com",   2, "Growth Manager",      "2018-11-20", 1),
        (5,  "Eva Torres",     "eva@corp.com",     3, "Data Scientist",      "2022-05-09", 1),
        (6,  "Frank Osei",     "frank@corp.com",   1, "Engineer",            "2023-02-28", 1),
        (7,  "Grace Müller",   "grace@corp.com",   4, "HR Generalist",       "2020-09-14", 1),
        (8,  "Henry Tanaka",   "henry@corp.com",   2, "Content Strategist",  "2021-08-03", 0),
        (9,  "Iris Novak",     "iris@corp.com",    3, "Senior Data Scientist","2019-06-17",1),
        (10, "James Walker",   "james@corp.com",   1, "Engineering Manager", "2017-04-05", 1),
    ],
    "projects": [
        (1, "Platform Rewrite",    1, "2023-01-01", None,         "active",    450_000),
        (2, "Q4 Campaign",         2, "2023-09-01", "2023-12-31", "completed", 120_000),
        (3, "Churn Predictor",     3, "2023-03-15", None,         "active",    200_000),
        (4, "Onboarding Revamp",   4, "2023-06-01", "2023-09-30", "completed",  60_000),
        (5, "Recommendation API",  1, "2024-01-10", None,         "active",    300_000),
    ],
    "salaries": [
        (1,  1,  185_000, "2023-01-01"),
        (2,  2,  165_000, "2023-01-01"),
        (3,  3,  158_000, "2023-01-01"),
        (4,  4,  140_000, "2023-01-01"),
        (5,  5,  148_000, "2023-01-01"),
        (6,  6,  130_000, "2023-01-01"),
        (7,  7,  110_000, "2023-01-01"),
        (8,  8,   95_000, "2023-01-01"),
        (9,  9,  175_000, "2023-01-01"),
        (10, 10, 210_000, "2023-01-01"),
    ],
    "project_assignments": [
        (1, 1,  "Tech Lead"),
        (1, 2,  "Backend"),
        (1, 10, "Sponsor"),
        (2, 4,  "Lead"),
        (2, 8,  "Content"),
        (3, 3,  "ML Lead"),
        (3, 5,  "Analyst"),
        (3, 9,  "Advisor"),
        (4, 7,  "Lead"),
        (5, 1,  "Architect"),
        (5, 6,  "Engineer"),
        (5, 2,  "Backend"),
    ],
}

def seed():
    engine = get_engine()
    with engine.begin() as conn:
        for ddl in DDL:
            conn.execute(text(ddl))
        for table, rows in DATA.items():
            conn.execute(text(f"DELETE FROM {table}"))
            for row in rows:
                placeholders = ", ".join(f":v{i}" for i in range(len(row)))
                params = {f"v{i}": v for i, v in enumerate(row)}
                conn.execute(text(f"INSERT INTO {table} VALUES ({placeholders})"), params)
    print("✓ Database seeded at data/company.db")
    print("  Tables: departments, employees, projects, salaries, project_assignments")

if __name__ == "__main__":
    seed()