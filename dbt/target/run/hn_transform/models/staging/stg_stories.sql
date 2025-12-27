create or replace view
    "AwsDataCatalog"."hn_db"."stg_stories"
  as
    -- Staging model for stories with cleaned data


SELECT
    id AS story_id,
    title,
    score,
    url,
    author,
    from_unixtime(time) AS posted_at,
    date(from_unixtime(time)) AS posted_date
FROM "AwsDataCatalog"."hn_db"."stories"
WHERE id IS NOT NULL
