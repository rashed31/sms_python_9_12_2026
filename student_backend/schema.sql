-- Open this in MySQL Workbench and run it (lightning-bolt icon).

CREATE DATABASE IF NOT EXISTS student_mgmt;
USE student_mgmt;

CREATE TABLE IF NOT EXISTS students (
    roll INT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INT NOT NULL,
    email VARCHAR(150) NOT NULL,
    session VARCHAR(20) NOT NULL,
    english_score INT NOT NULL,
    math_score INT NOT NULL,
    history_score INT NOT NULL
);

-- Reuses the same app user created for fetch_blueprint_project, just
-- grants it access to this database too. Safe to run even if it already exists.
CREATE USER IF NOT EXISTS 'fetchapp'@'localhost' IDENTIFIED BY 'fetchapp_pw';
GRANT ALL PRIVILEGES ON student_mgmt.* TO 'fetchapp'@'localhost';
FLUSH PRIVILEGES;
