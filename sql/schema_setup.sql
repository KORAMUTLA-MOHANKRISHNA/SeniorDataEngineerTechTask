CREATE TABLE IF NOT EXISTS kmk_users (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    username TEXT NOT NULL,
    email TEXT NOT NULL,
    street TEXT,
    suite TEXT,
    city TEXT,
    zipcode TEXT,
    geo_lat REAL,
    geo_lng REAL,
    phone TEXT,
    website TEXT,
    company_name TEXT,
    company_catch_phrase TEXT,
    company_bs TEXT
);

CREATE TABLE IF NOT EXISTS kmk_posts (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    title TEXT NOT NULL,
    body TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('lengthy', 'concise')),
    FOREIGN KEY (user_id) REFERENCES kmk_users (id)
);

CREATE TABLE IF NOT EXISTS kmk_enriched_posts (
    post_id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    username TEXT,
    user_name TEXT,
    user_email TEXT,
    city TEXT,
    company_name TEXT,
    title TEXT NOT NULL,
    body TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('lengthy', 'concise')),
    FOREIGN KEY (user_id) REFERENCES kmk_users (id)
);
