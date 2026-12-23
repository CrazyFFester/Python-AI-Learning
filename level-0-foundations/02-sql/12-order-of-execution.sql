SELECT m.director, SUM(COALESCE(b.domestic_sales, 0) + COALESCE(b.international_sales, 0)) as total_sales
FROM movies AS m
JOIN boxoffice AS b ON m.id = b.movie_id
GROUP BY m.director;
