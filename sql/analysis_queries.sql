USE business_analysis;

-- 1. View all orders with customer and product details
SELECT o.order_id, o.order_date, c.customer_name, p.product_name,
       p.category, o.quantity, o.unit_price,
       o.quantity * o.unit_price AS revenue, o.status
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
JOIN products p ON o.product_id = p.product_id
ORDER BY o.order_date;

-- 2. Overall business performance
SELECT COUNT(*) AS total_orders,
       SUM(quantity) AS units_sold,
       ROUND(SUM(quantity * unit_price), 2) AS total_revenue,
       ROUND(AVG(quantity * unit_price), 2) AS average_order_value
FROM orders
WHERE status = 'Completed';

-- 3. Monthly sales trend
SELECT DATE_FORMAT(order_date, '%Y-%m') AS sales_month,
       ROUND(SUM(quantity * unit_price), 2) AS revenue
FROM orders
WHERE status = 'Completed'
GROUP BY DATE_FORMAT(order_date, '%Y-%m')
ORDER BY sales_month;

-- 4. Best-selling products
SELECT p.product_name, SUM(o.quantity) AS units_sold,
       ROUND(SUM(o.quantity * o.unit_price), 2) AS revenue
FROM orders o
JOIN products p ON o.product_id = p.product_id
WHERE o.status = 'Completed'
GROUP BY p.product_id, p.product_name
ORDER BY revenue DESC;

-- 5. Top customers
SELECT c.customer_name, c.city,
       COUNT(o.order_id) AS order_count,
       ROUND(SUM(o.quantity * o.unit_price), 2) AS total_spent
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
WHERE o.status = 'Completed'
GROUP BY c.customer_id, c.customer_name, c.city
ORDER BY total_spent DESC
LIMIT 5;

-- 6. Category-wise performance
SELECT p.category, SUM(o.quantity) AS units_sold,
       ROUND(SUM(o.quantity * o.unit_price), 2) AS revenue
FROM orders o
JOIN products p ON o.product_id = p.product_id
WHERE o.status = 'Completed'
GROUP BY p.category
ORDER BY revenue DESC;

-- 7. Region-wise performance
SELECT c.region, COUNT(o.order_id) AS total_orders,
       ROUND(SUM(o.quantity * o.unit_price), 2) AS revenue
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
WHERE o.status = 'Completed'
GROUP BY c.region
ORDER BY revenue DESC;

-- 8. Orders that are not completed
SELECT status, COUNT(*) AS order_count
FROM orders
GROUP BY status
ORDER BY order_count DESC;
