SELECT *
FROM {{ ref('fct_sales') }}
WHERE revenue IS NULL