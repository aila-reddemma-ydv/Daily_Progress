USE CollegeDB;
ALTER TABLE Library
RENAME TO Books;

TRUNCATE TABLE Books;

DROP TABLE Books;

UPDATE Students
SET marks = 90
WHERE student_name = 'Amit';

UPDATE Students
SET city = 'Bangalore'
WHERE student_name = 'Rahul';

UPDATE Students
SET marks = marks + 5;

UPDATE Students
SET marks = marks + 10
WHERE dept_id = 1;

DELETE FROM Students
WHERE student_id = 114;

DELETE FROM Students
WHERE marks < 70;
