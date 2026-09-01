use company_db;
select * from employees;
/*DELIMITER //

CREATE PROCEDURE get_all_employees()
BEGIN
	SELECT * FROM employees;
END//
DELIMITER;*/
/*
IN:give your value to precudere
out:take precedure value using session variable @variablename
INOUT:YOU+PROCEDURE+YOU
*/
DELIMITER //

CREATE PROCEDURE get_all_employees()
BEGIN
    SELECT * FROM employees;
END //

DELIMITER ;

/*with parameter*/
DELIMITER //

CREATE PROCEDURE get_employees_by_department(
    IN dept_name VARCHAR(50)
)
BEGIN
    SELECT *
    FROM employees
    WHERE department = dept_name;
END //

DELIMITER ;

/*with out parameter*/

CREATE PROCEDURE count_department_employees(
    IN dept_name VARCHAR(50),
    OUT emp_count INT
)
BEGIN
    SELECT COUNT(*)
    INTO emp_count
    FROM employees
    WHERE department = dept_name;
END //



DELIMITER //

CREATE PROCEDURE add_employee(
    IN emp_name VARCHAR(100),
    IN emp_department VARCHAR(50),
    IN emp_salary DECIMAL(10,2),
    IN emp_joining_date DATE
)
BEGIN
    INSERT INTO employees
        (name, department, salary, joining_date)
    VALUES
        (emp_name, emp_department, emp_salary, emp_joining_date);
END //

DELIMITER ;


CALL get_all_employess();
CALL get_employees_by_department('IT');
CALL count_it_employees('IT',@count);
SELECT @count;
CALL add_employee(
    'Suresh',
    'IT',
    65000,
    '2025-01-15'
);
