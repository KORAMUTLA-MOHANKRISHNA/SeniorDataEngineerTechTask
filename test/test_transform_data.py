from etl_pipeline.transform_data import enrich_posts, transform_posts, transform_users

def test_transform_users_flattens_nested_fields():
    raw = [{
        "id": 1, "name": "Leanne Graham", "username": "Bret", "email": "Sincere@april.biz",
        "address": {"street": "Kulas Light", "suite": "Apt. 556", "city": "Gwenborough", "zipcode": "92998-3874", "geo": {"lat": "-37.3159", "lng": "81.1496"}},
        "phone": "1-770-736-8031", "website": "hildegard.org",
        "company": {"name": "Romaguera-Crona", "catchPhrase": "Multi-layered", "bs": "harness"},
    }]
    result = transform_users(raw)
    assert result[0]["city"] == "Gwenborough"
    assert result[0]["geo_lat"] == -37.3159
    assert result[0]["company_name"] == "Romaguera-Crona"

def test_transform_posts_status_threshold():
    raw = [
        {"id": 1, "userId": 1, "title": "Short", "body": "a" * 150},
        {"id": 2, "userId": 1, "title": "Long", "body": "a" * 151},
    ]
    result = transform_posts(raw)
    assert result[0]["status"] == "concise"
    assert result[1]["status"] == "lengthy"

def test_enrich_posts_merges_user_data():
    users = [{"id": 1, "username": "Bret", "name": "Leanne", "email": "a@b.com", "city": "Hyd", "company_name": "Acme"}]
    posts = [{"id": 10, "user_id": 1, "title": "Hello", "body": "World", "status": "concise"}]
    enriched = enrich_posts(users, posts)
    assert enriched[0]["username"] == "Bret"
    assert enriched[0]["city"] == "Hyd"
    assert enriched[0]["post_id"] == 10
