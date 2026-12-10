
WITH book_sales AS (
    SELECT
        b.title,
        b.genre,
        SUM(s.units) AS units,
        SUM(s.revenue) AS revenue
    FROM books b
    JOIN sales s
        ON b.book_id = s.book_id
    GROUP BY b.book_id, b.title, b.genre
),

stats AS (
    SELECT
        AVG(revenue) AS avg_revenue,
        SUM(revenue) AS total_revenue
    FROM book_sales
)

SELECT
    bs.title,
    bs.genre,
    bs.units,
    bs.revenue,
    ROUND(
        (bs.revenue * 100.0 / st.total_revenue), 2
    ) AS share_pct
FROM book_sales bs
CROSS JOIN stats st
WHERE bs.revenue > st.avg_revenue
ORDER BY bs.revenue DESC;