
  
    create table "AwsDataCatalog"."hn_db"."story_analytics"
  with (
    table_type='hive',
    is_external=true,external_location='s3://data-engineering-project-demo/athena-results/tables/hn_db/story_analytics/24d24322-a08c-48eb-b08c-e5671e418f33',
    format='parquet'
  )
  as
    -- Story analytics with engagement metrics


WITH story_comments AS (
    SELECT
        story_id,
        COUNT(*) AS comment_count
    FROM "AwsDataCatalog"."hn_db"."stg_comments"
    GROUP BY story_id
)

SELECT
    s.story_id,
    s.title,
    s.score,
    s.author,
    s.posted_at,
    s.posted_date,
    u.karma AS author_karma,
    u.user_tier AS author_tier,
    COALESCE(c.comment_count, 0) AS comment_count,
    s.score + COALESCE(c.comment_count, 0) * 2 AS engagement_score
FROM "AwsDataCatalog"."hn_db"."stg_stories" s
LEFT JOIN story_comments c ON s.story_id = c.story_id
LEFT JOIN "AwsDataCatalog"."hn_db"."stg_users" u ON s.author = u.username

  