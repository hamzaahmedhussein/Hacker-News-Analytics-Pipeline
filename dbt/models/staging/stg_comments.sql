-- Staging model for comments
{{ config(materialized='view') }}

SELECT
    id AS comment_id,
    story_id,
    text AS comment_text,
    author,
    from_unixtime(time) AS commented_at
FROM {{ source('raw_hn', 'comments') }}
WHERE id IS NOT NULL
