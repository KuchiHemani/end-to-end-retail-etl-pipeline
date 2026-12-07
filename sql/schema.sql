CREATE TABLE IF NOT EXISTS orders (
  order_id TEXT PRIMARY KEY, order_date DATE, customer_id TEXT,
  product TEXT, category TEXT, quantity INTEGER,
  unit_price DECIMAL(12,2), revenue DECIMAL(12,2), status TEXT
);
