-- https://leetcode.com/problems/managers-with-at-least-5-direct-reports/
SELECT m.name
FROM employee AS m
JOIN employee AS e ON m.id = e.managerId
GROUP BY m.id, m.name
HAVING COUNT(e.managerId) >= 5;
