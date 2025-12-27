-- Daily comment activity


SELECT
    date(commented_at) AS report_date,
    COUNT(*) AS total_comments,
    COUNT(DISTINCT author) AS unique_authors
FROM "AwsDataCatalog"."hn_db"."stg_comments"
GROUP BY date(commented_at)
ORDER BY report_date DESC