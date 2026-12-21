SELECT DISTINCT(e.role), b.building_name
FROM buildings AS b
LEFT JOIN employees AS e ON b.building_name = e.building;
