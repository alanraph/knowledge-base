-- PostgreSQL/ANSI-style example: deterministic latest order per customer
WITH ranked AS (
 SELECT customer_id, order_id, created_at,
 ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY created_at DESC, order_id DESC) AS rn
 FROM orders
)
SELECT customer_id, order_id, created_at FROM ranked WHERE rn = 1;
