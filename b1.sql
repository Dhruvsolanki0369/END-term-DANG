SELECT
    b.genre,
    SUM(b.price * s.qty) AS total_revenue
FROM books b
INNER JOIN sales s
ON b.book_id = s.book_id
GROUP BY b.genre
HAVING SUM(b.price * s.qty) > 1000
ORDER BY total_revenue DESC;