CREATE DATABASE IF NOT EXISTS college_db;
USE college_db;
CREATE TABLE IF NOT EXISTS student (
 student_id INT PRIMARY KEY, name VARCHAR(40), department VARCHAR(20),
 semester INT, email VARCHAR(80), cgpa DECIMAL(3,1)
);
INSERT INTO student VALUES
(1,'Rahul','CSE',4,'rahul@example.com',8.7),
(2,'Priya','ISE',4,'priya@example.com',9.1),
(3,'Amit','ECE',3,'amit@example.com',7.8)
ON DUPLICATE KEY UPDATE name=VALUES(name), department=VALUES(department),
semester=VALUES(semester), email=VALUES(email), cgpa=VALUES(cgpa);
SELECT * FROM student;
SELECT name,cgpa FROM student WHERE cgpa >= 8.5;
SELECT department,COUNT(*) FROM student GROUP BY department;
