--1)---
SELECT b.title
FROM books b
LEFT JOIN sales s
ON b.book_id = s.book_id
WHERE s.sale_id IS NULL;

--2)---
SELECT
    COALESCE(payment, 'Unknown') AS payment_mode,
    COUNT(*) AS total_sales
FROM sales
GROUP BY COALESCE(payment, 'Unknown')
ORDER BY total_sales DESC;