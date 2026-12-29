-- https://leetcode.com/problems/replace-employee-id-with-the-unique-identifier/
SELECT en.unique_id, e.name
FROM employees AS e
LEFT JOIN employeeUNI AS en ON e.id = en.id;
