SELECT *
FROM movies as m
INNER JOIN boxoffice as b ON m.id = b.movie_id
ORDER BY b.rating DESC;
