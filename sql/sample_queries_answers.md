# SQL Analysis Challenge Answers

## 1. Top 5 users that post the longest posts (excl. the post title)

| user_id | name | username | max_body_length |
| :--- | :--- | :--- | :--- |
| 2 | Ervin Howell | Antonette | 225 |
| 7 | Kurtis Weissnat | Elwyn.Skiles | 218 |
| 10 | Clementina DuBuque | Moriah.Stanton | 215 |
| 4 | Patricia Lebsack | Karianne | 212 |
| 1 | Leanne Graham | Bret | 206 |

```sql
SELECT
    u.id AS user_id,
    u.name,
    u.username,
    MAX(LENGTH(p.body)) AS max_body_length
FROM kmk_posts p
JOIN kmk_users u ON p.user_id = u.id
GROUP BY u.id, u.name, u.username
ORDER BY max_body_length DESC, u.id ASC
LIMIT 5;
```

## 2. Average post length for those top 5 users (incl. the post title)

| user_id | name | username | avg_total_post_length |
| :--- | :--- | :--- | :--- |
| 2 | Ervin Howell | Antonette | 202.9 |
| 7 | Kurtis Weissnat | Elwyn.Skiles | 200.9 |
| 10 | Clementina DuBuque | Moriah.Stanton | 190.1 |
| 4 | Patricia Lebsack | Karianne | 217.4 |
| 1 | Leanne Graham | Bret | 198.3 |

```sql
WITH top_5_users AS (
    SELECT
        p.user_id,
        MAX(LENGTH(p.body)) AS max_body_length
    FROM kmk_posts p
    GROUP BY p.user_id
    ORDER BY max_body_length DESC, p.user_id ASC
    LIMIT 5
)
SELECT
    u.id AS user_id,
    u.name,
    u.username,
    ROUND(AVG(LENGTH(p.title) + LENGTH(p.body)), 2) AS avg_total_post_length
FROM top_5_users t
JOIN kmk_posts p ON p.user_id = t.user_id
JOIN kmk_users u ON u.id = t.user_id
GROUP BY u.id, u.name, u.username
ORDER BY t.max_body_length DESC, u.id ASC;
```

## 3. Day of the week when the most `lengthy` posts are created

| day_of_week | lengthy_post_count |
| :--- | :--- |
| Thursday | 62 |

```sql
SELECT
    CASE CAST(STRFTIME('%w', 0, '+' || id || ' days', 'unixepoch') AS INTEGER)
        WHEN 0 THEN 'Sunday'
        WHEN 1 THEN 'Monday'
        WHEN 2 THEN 'Tuesday'
        WHEN 3 THEN 'Wednesday'
        WHEN 4 THEN 'Thursday'
        WHEN 5 THEN 'Friday'
        WHEN 6 THEN 'Saturday'
    END AS day_of_week,
    COUNT(*) AS lengthy_post_count
FROM kmk_posts
WHERE status = 'lengthy'
GROUP BY day_of_week
ORDER BY lengthy_post_count DESC;
```