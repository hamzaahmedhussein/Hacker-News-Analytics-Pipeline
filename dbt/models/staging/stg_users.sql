-- Staging model for users
{{ config(materialized='view') }}

SELECT
    id AS username,
    karma,
    from_unixtime(created) AS account_created_at,
    CASE
        WHEN karma >= 10000 THEN 'power_user'
        WHEN karma >= 1000 THEN 'active_user'
        WHEN karma >= 100 THEN 'regular_user'
        ELSE 'new_user'
    END AS user_tier
FROM {{ source('raw_hn', 'users') }}
WHERE id IS NOT NULL
