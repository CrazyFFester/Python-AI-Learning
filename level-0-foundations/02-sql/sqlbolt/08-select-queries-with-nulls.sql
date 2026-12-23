SELECT *
FROM buildings as b
LEFT JOIN employees as e ON b.building_name = e.building
WHERE e.building IS NULL;
