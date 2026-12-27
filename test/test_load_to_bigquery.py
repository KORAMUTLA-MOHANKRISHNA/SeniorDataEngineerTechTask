import sqlite3
from pathlib import Path
from etl_pipeline.load_to_database import load_to_sqlite
from etl_pipeline.transform_data import enrich_posts

def test_load_to_sqlite(tmp_path: Path):
    db_file = tmp_path / "test.db"
    schema_file = Path(__file__).resolve().parent.parent / "sql" / "schema_setup.sql"
    users = [{"id": 1, "name": "Test", "username": "t", "email": "t@e.com", "street": None, "suite": None, "city": "C", "zipcode": None, "geo_lat": 1.0, "geo_lng": 2.0, "phone": None, "website": None, "company_name": "Co", "company_catch_phrase": None, "company_bs": None}]
    posts = [{"id": 1, "user_id": 1, "title": "T", "body": "B", "status": "concise"}]
    enriched = enrich_posts(users, posts)
    load_to_sqlite(users, posts, enriched, db_path=db_file, schema_path=schema_file)
    conn = sqlite3.connect(db_file)
    count = conn.execute("SELECT COUNT(*) FROM kmk_enriched_posts").fetchone()[0]
    conn.close()
    assert count == 1
