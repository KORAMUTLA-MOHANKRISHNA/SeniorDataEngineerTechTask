import logging
import sqlite3
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)
ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_DB_PATH = ROOT_DIR / "etl_database.db"
DEFAULT_SCHEMA_PATH = ROOT_DIR / "sql" / "schema_setup.sql"

def load_to_sqlite(
    users: list[dict[str, Any]],
    posts: list[dict[str, Any]],
    enriched: list[dict[str, Any]],
    db_path: Path = DEFAULT_DB_PATH,
    schema_path: Path = DEFAULT_SCHEMA_PATH,
) -> None:
    conn = sqlite3.connect(db_path)
    try:
        conn.execute("PRAGMA foreign_keys = ON;")
        schema_sql = schema_path.read_text(encoding="utf-8")
        conn.executescript(schema_sql)

        conn.executemany(
            """
            INSERT OR REPLACE INTO kmk_users (
                id, name, username, email, street, suite, city, zipcode,
                geo_lat, geo_lng, phone, website, company_name,
                company_catch_phrase, company_bs
            ) VALUES (
                :id, :name, :username, :email, :street, :suite, :city, :zipcode,
                :geo_lat, :geo_lng, :phone, :website, :company_name,
                :company_catch_phrase, :company_bs
            )
            """,
            users,
        )
        conn.executemany(
            "INSERT OR REPLACE INTO kmk_posts (id, user_id, title, body, status) VALUES (:id, :user_id, :title, :body, :status)",
            posts,
        )
        conn.executemany(
            """
            INSERT OR REPLACE INTO kmk_enriched_posts (
                post_id, user_id, username, user_name, user_email,
                city, company_name, title, body, status
            ) VALUES (
                :post_id, :user_id, :username, :user_name, :user_email,
                :city, :company_name, :title, :body, :status
            )
            """,
            enriched,
        )
        conn.commit()
        logger.info("Loaded %d users, %d posts, and %d enriched posts into %s", len(users), len(posts), len(enriched), db_path)
    finally:
        conn.close()
