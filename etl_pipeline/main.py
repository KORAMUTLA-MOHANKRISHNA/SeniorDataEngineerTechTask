import logging
from etl_pipeline.api_client import fetch_json
from etl_pipeline.load_to_database import load_to_sqlite
from etl_pipeline.transform_data import enrich_posts, transform_posts, transform_users

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")

def run_etl() -> None:
    raw_users = fetch_json("/users")
    raw_posts = fetch_json("/posts")
    users = transform_users(raw_users)
    posts = transform_posts(raw_posts)
    enriched = enrich_posts(users, posts)
    load_to_sqlite(users, posts, enriched)

if __name__ == "__main__":
    run_etl()
