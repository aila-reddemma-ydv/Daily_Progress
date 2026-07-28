USE CollegeDB;
#INSERT INTO St
SELECT *
FROM Students;

SELECT *
FROM Students
WHERE city IN ('Delhi', 'Mumbai');

SELECT *
FROM Students
WHERE student_name LIKE 'A%';


SELECT *
FROM Students
WHERE student_name LIKE '%a';

SELECT *
FROM Students
WHERE phone IS NULL;


SELECT *
FROM Students
WHERE marks IS NOT NULL;