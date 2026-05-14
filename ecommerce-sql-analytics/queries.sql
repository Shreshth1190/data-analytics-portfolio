-- === revenue_by_month ===
SELECT
  substr(o.order_date, 1, 7) AS order_month,
  ROUND(SUM(ol.quantity * ol.unit_price_usd), 2) AS revenue_usd
FROM orders o
JOIN order_lines ol ON o.order_id = ol.order_id
GROUP BY 1
ORDER BY 1;

-- === top_categories ===
SELECT
  p.category,
  ROUND(SUM(ol.quantity * ol.unit_price_usd), 2) AS revenue_usd
FROM order_lines ol
JOIN products p ON ol.product_id = p.product_id
GROUP BY p.category
ORDER BY revenue_usd DESC;

-- === aov_and_orders_per_customer ===
SELECT
  ROUND(AVG(order_total), 2) AS avg_order_value_usd,
  ROUND(COUNT(*) * 1.0 / COUNT(DISTINCT customer_id), 2) AS avg_orders_per_customer
FROM (
  SELECT
    o.customer_id,
    o.order_id,
    SUM(ol.quantity * ol.unit_price_usd) AS order_total
  FROM orders o
  JOIN order_lines ol ON o.order_id = ol.order_id
  GROUP BY o.customer_id, o.order_id
);

-- === country_mix ===
SELECT
  c.country,
  COUNT(DISTINCT c.customer_id) AS customers,
  ROUND(SUM(ol.quantity * ol.unit_price_usd), 2) AS revenue_usd
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_lines ol ON o.order_id = ol.order_id
GROUP BY c.country
ORDER BY revenue_usd DESC;
