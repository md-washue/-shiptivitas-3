-- TYPE YOUR SQL QUERY BELOW

-- PART 1: Create a SQL query that maps out the daily average users before and after the feature change

-- 1A. Daily Active Users (DAU) per day, labeled Before vs. After the 2018-06-02 Kanban release
SELECT
    DATE(login_timestamp, 'unixepoch') AS login_date,
    CASE
        WHEN DATE(login_timestamp, 'unixepoch') < '2018-06-02' THEN 'Before Feature'
        ELSE 'After Feature'
    END AS period,
    COUNT(DISTINCT user_id) AS daily_active_users
FROM login_history
GROUP BY login_date
ORDER BY login_date;

-- 1B. Summary: Average Daily Active Users Before vs. After 2018-06-02
WITH daily_users AS (
    SELECT
        DATE(login_timestamp, 'unixepoch') AS login_date,
        CASE
            WHEN DATE(login_timestamp, 'unixepoch') < '2018-06-02' THEN 'Before Feature'
            ELSE 'After Feature'
        END AS period,
        COUNT(DISTINCT user_id) AS dau
    FROM login_history
    GROUP BY login_date
)
SELECT
    period,
    COUNT(*) AS active_days,
    ROUND(AVG(dau), 2) AS avg_daily_active_users,
    MIN(dau) AS min_dau,
    MAX(dau) AS max_dau
FROM daily_users
GROUP BY period;


-- PART 2: Create a SQL query that indicates the number of status changes by card

-- Counts actual status transitions per card (excluding initial card creation where oldStatus IS NULL)
SELECT
    c.id AS card_id,
    c.name AS card_name,
    c.status AS current_status,
    COUNT(cch.id) AS status_changes
FROM card c
LEFT JOIN card_change_history cch
    ON c.id = cch.cardID
    AND cch.oldStatus IS NOT NULL
    AND cch.oldStatus != cch.newStatus
GROUP BY c.id, c.name, c.status
ORDER BY status_changes DESC, c.id ASC;