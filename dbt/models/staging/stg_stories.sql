-- Staging model for stories with cleaned data
{{ config(materialized='view') }}

SELECT
    id AS story_id,
    title,
    score,
    url,
    author,
    from_unixtime(time) AS posted_at,
    date(from_unixtime(time)) AS posted_date
FROM {{ source('raw_hn', 'stories') }}
WHERE id IS NOT NULL
