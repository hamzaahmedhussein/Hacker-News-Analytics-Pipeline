create or replace view
    "AwsDataCatalog"."hn_db"."stg_comments"
  as
    -- Staging model for comments


SELECT
    id AS comment_id,
    story_id,
    text AS comment_text,
    author,
    from_unixtime(time) AS commented_at
FROM "AwsDataCatalog"."hn_db"."comments"
WHERE id IS NOT NULL
