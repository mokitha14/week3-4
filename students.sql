
CREATE TABLE students (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    maths INT,
    science INT,
    avg FLOAT,
    grade CHAR(1)
);

INSERT INTO students VALUES
(1, 'Arun', 85, 90, 87.5, 'A'),
(2, 'Bala', 70, 75, 72.5, 'B'),
(3, 'Charu', 92, 88, 90, 'A');


SELECT * FROM students WHERE avg > 80;
