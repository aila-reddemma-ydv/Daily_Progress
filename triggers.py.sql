USE company_db;

SELECT * FROM employees;
SELECT * FROM salary_audit;

DELIMITER //

CREATE TRIGGER validate_salary
BEFORE INSERT ON employees
FOR EACH ROW
BEGIN

    IF NEW.salary < 0 THEN

        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Salary cannot be negative';

    END IF;

END //

DELIMITER ;

INSERT INTO employees
(name, department, salary, joining_date)
VALUES
('Test', 'IT', -5000, '2026-08-25');

DELIMITER //

CREATE TRIGGER salary_update_audit
AFTER UPDATE ON employees
FOR EACH ROW
BEGIN

    IF OLD.salary <> NEW.salary THEN

        INSERT INTO salary_audit
        (
            emp_id,
            old_salary,
            new_salary
        )
        VALUES
        (
            OLD.emp_id,
            OLD.salary,
            NEW.salary
        );

    END IF;

END //

DELIMITER ;

UPDATE salary_audit set salary=6000 where emp_id=1;

select * from salary_audit;