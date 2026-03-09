CREATE TABLE IF NOT EXISTS analytics.sales (
    invoice_no VARCHAR(20),
    stock_code VARCHAR(20),
    description TEXT,
    quantity INT,
    invoice_date TIMESTAMP,
    unit_price FLOAT,
    customer_id INT,
    country VARCHAR(100)
);