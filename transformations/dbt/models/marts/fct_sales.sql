SELECT
    invoice_no,
    stock_code,
    description,
    quantity,
    unit_price,
    revenue,
    customer_id,
    country
FROM {{ ref('stg_events') }}