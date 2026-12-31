-- https://leetcode.com/problems/percentage-of-users-attended-a-contest/
SELECT contest_id, ROUND(COUNT(*) * 100.0 / (SELECT
    COUNT(*) FROM users), 2) AS percentage
FROM register
GROUP BY contest_id
ORDER BY percentage DESC, contest_id;
