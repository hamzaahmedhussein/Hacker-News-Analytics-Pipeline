-- Daily comment activity
{{ config(materialized='table') }}

SELECT
    date(commented_at) AS report_date,
    COUNT(*) AS total_comments,
    COUNT(DISTINCT author) AS unique_authors
FROM {{ ref('stg_comments') }}
GROUP BY date(commented_at)
ORDER BY report_date DESC
