CREATE TABLE IF NOT EXISTS analytics.sales (

    invoice_no VARCHAR(50),
    stock_code VARCHAR(50),
    description TEXT,
    quantity INTEGER,
    unit_price FLOAT,
    revenue FLOAT,
    customer_id INTEGER,
    country VARCHAR(100)

);