-- 1. Top 5 users that post the longest posts (excl. the post title)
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

-- 2. For each of these top 5 users, calculate their average post length (incl. the post title)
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

-- 3. Day of the week when the most 'lengthy' posts are created (mock date: post id as day offset from UNIX epoch)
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