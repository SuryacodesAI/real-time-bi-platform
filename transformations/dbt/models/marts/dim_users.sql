SELECT
    customer_id,
    total_orders,
    total_spent
FROM {{ ref('int_sessions') }}