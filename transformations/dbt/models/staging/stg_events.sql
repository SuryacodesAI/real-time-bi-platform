SELECT
    invoice_no,
    stock_code,
    description,
    quantity,
    unit_price,
    quantity * unit_price AS revenue,
    customer_id,
    country
FROM analytics.sales