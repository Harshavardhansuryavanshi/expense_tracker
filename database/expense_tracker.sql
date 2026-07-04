CREATE DATABASE expense_tracker;

USE expense_tracker;

----------------------------------------------------

CREATE TABLE users(

id INT AUTO_INCREMENT PRIMARY KEY,

name VARCHAR(100) NOT NULL,

email VARCHAR(100) UNIQUE NOT NULL,

password VARCHAR(255) NOT NULL,

created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);

----------------------------------------------------

CREATE TABLE income(

id INT AUTO_INCREMENT PRIMARY KEY,

user_id INT NOT NULL,

source VARCHAR(100),

amount DECIMAL(10,2),

income_date DATE,

created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

FOREIGN KEY(user_id)
REFERENCES users(id)
ON DELETE CASCADE

);

----------------------------------------------------

CREATE TABLE expense(

id INT AUTO_INCREMENT PRIMARY KEY,

user_id INT NOT NULL,

category VARCHAR(100),

amount DECIMAL(10,2),

description TEXT,

expense_date DATE,

created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

FOREIGN KEY(user_id)
REFERENCES users(id)
ON DELETE CASCADE

);