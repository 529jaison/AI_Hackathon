import os
from pathlib import Path

from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL, make_url

try:
    from dotenv import load_dotenv
except ImportError:
    load_dotenv = None


ROOT = Path(__file__).resolve().parents[2]
BACKEND_ROOT = ROOT / "backend"
SQL_FILES = [
    ROOT / "database" / "schema.sql",
    ROOT / "database" / "seed_data.sql",
]


if load_dotenv:
    load_dotenv(BACKEND_ROOT / ".env")


def build_server_url() -> URL | str:
    explicit_url = os.getenv("DATABASE_URL")
    if explicit_url:
        return make_url(explicit_url).set(database=None)

    return URL.create(
        "mysql+pymysql",
        username=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3306")),
    )


engine = create_engine(build_server_url(), pool_pre_ping=True)


def split_sql(script: str) -> list[str]:
    statements: list[str] = []
    current: list[str] = []

    for line in script.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("--"):
            continue
        current.append(line)
        if stripped.endswith(";"):
            statements.append("\n".join(current).rstrip(";"))
            current = []

    if current:
        statements.append("\n".join(current))

    return statements


def run_sql_file(path: Path) -> None:
    with engine.begin() as connection:
        for statement in split_sql(path.read_text(encoding="utf-8")):
            connection.execute(text(statement))


def main() -> None:
    for sql_file in SQL_FILES:
        print(f"Running {sql_file}")
        run_sql_file(sql_file)
    print("Database schema and test data loaded.")


if __name__ == "__main__":
    main()
