USE CollegeDB;

SELECT *
FROM Students
WHERE city = 'Delhi' AND marks > 80;

SELECT *
FROM Students
WHERE city = 'Mumbai' OR marks > 90;

SELECT *
FROM Students
WHERE NOT gender = 'Female';

SELECT *
FROM Students
WHERE city NOT IN ('Delhi', 'Mumbai');

SELECT *
FROM Students
WHERE marks NOT BETWEEN 70 AND 90;

SELECT student_name,
       marks,
       marks % 10 AS remainder
FROM Students;
