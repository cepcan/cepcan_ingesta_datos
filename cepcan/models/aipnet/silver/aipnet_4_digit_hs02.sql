WITH cte_read_country AS (

SELECT * FROM {{ ref('4_digit_hs02') }}

)

SELECT
    format('{:04d}', hs2002_code_upstream) as hs2002_code_upstream, 
    format('{:04d}',hs2002_code_downstream) as hs2002_code_downstream,
FROM cte_read_country