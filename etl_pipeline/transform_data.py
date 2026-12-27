from typing import Any

def transform_users(raw_users: list[dict[str, Any]]) -> list[dict[str, Any]]:
    cleaned = []
    for u in raw_users:
        address = u.get("address") or {}
        geo = address.get("geo") or {}
        company = u.get("company") or {}
        cleaned.append({
            "id": u["id"],
            "name": u.get("name", ""),
            "username": u.get("username", ""),
            "email": u.get("email", ""),
            "street": address.get("street"),
            "suite": address.get("suite"),
            "city": address.get("city"),
            "zipcode": address.get("zipcode"),
            "geo_lat": float(geo["lat"]) if geo.get("lat") is not None else None,
            "geo_lng": float(geo["lng"]) if geo.get("lng") is not None else None,
            "phone": u.get("phone"),
            "website": u.get("website"),
            "company_name": company.get("name"),
            "company_catch_phrase": company.get("catchPhrase"),
            "company_bs": company.get("bs"),
        })
    return cleaned

def transform_posts(raw_posts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    cleaned = []
    for p in raw_posts:
        body = p.get("body") or ""
        status = "lengthy" if len(body) > 150 else "concise"
        cleaned.append({
            "id": p["id"],
            "user_id": p["userId"],
            "title": p.get("title") or "",
            "body": body,
            "status": status,
        })
    return cleaned

def enrich_posts(users: list[dict[str, Any]], posts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    user_map = {u["id"]: u for u in users}
    enriched = []
    for p in posts:
        u = user_map.get(p["user_id"], {})
        enriched.append({
            "post_id": p["id"],
            "user_id": p["user_id"],
            "username": u.get("username"),
            "user_name": u.get("name"),
            "user_email": u.get("email"),
            "city": u.get("city"),
            "company_name": u.get("company_name"),
            "title": p["title"],
            "body": p["body"],
            "status": p["status"],
        })
    return enriched
