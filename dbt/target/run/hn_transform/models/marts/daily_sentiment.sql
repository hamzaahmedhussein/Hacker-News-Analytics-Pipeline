
  
    create table "AwsDataCatalog"."hn_db"."daily_sentiment"
  with (
    table_type='hive',
    is_external=true,external_location='s3://data-engineering-project-demo/athena-results/tables/hn_db/daily_sentiment/61264948-7cbb-4807-b3c1-322db70b79a5',
    format='parquet'
  )
  as
    -- Daily comment activity


SELECT
    date(commented_at) AS report_date,
    COUNT(*) AS total_comments,
    COUNT(DISTINCT author) AS unique_authors
FROM "AwsDataCatalog"."hn_db"."stg_comments"
GROUP BY date(commented_at)
ORDER BY report_date DESC

  