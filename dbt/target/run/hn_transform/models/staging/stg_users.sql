create or replace view
    "AwsDataCatalog"."hn_db"."stg_users"
  as
    -- Staging model for users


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
FROM "AwsDataCatalog"."hn_db"."users"
WHERE id IS NOT NULL
