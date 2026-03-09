SELECT
    customer_id,
    COUNT(invoice_no) AS total_orders,
    SUM(revenue) AS total_spent
FROM {{ ref('stg_events') }}
GROUP BY customer_id