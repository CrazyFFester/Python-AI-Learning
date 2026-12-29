-- https://leetcode.com/problems/employee-bonus/
SELECT e.name, b.bonus
FROM employee AS e
LEFT JOIN bonus AS b ON e.empID = b.empID
WHERE b.bonus < 1_000 OR b.bonus IS NULL;
