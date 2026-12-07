-- 1. Total completed sales
SELECT
    ROUND(SUM(revenue), 2) AS total_revenue
FROM orders
WHERE status = 'completed';

-- 2. Revenue by product category
SELECT
    category,
    ROUND(SUM(revenue), 2) AS total_revenue
FROM orders
WHERE status = 'completed'
GROUP BY category
ORDER BY total_revenue DESC;

-- 3. Daily completed sales
SELECT
    order_date,
    COUNT(*) AS completed_orders,
    ROUND(SUM(revenue), 2) AS daily_revenue
FROM orders
WHERE status = 'completed'
GROUP BY order_date
ORDER BY order_date;

-- 4. Top-selling products by revenue
SELECT
    product,
    SUM(quantity) AS units_sold,
    ROUND(SUM(revenue), 2) AS total_revenue
FROM orders
WHERE status = 'completed'
GROUP BY product
ORDER BY total_revenue DESC;

-- 5. Customer purchase analysis
SELECT
    customer_id,
    COUNT(*) AS completed_orders,
    ROUND(SUM(revenue), 2) AS customer_revenue
FROM orders
WHERE status = 'completed'
GROUP BY customer_id
ORDER BY customer_revenue DESC;
