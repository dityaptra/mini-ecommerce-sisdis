CREATE DATABASE IF NOT EXISTS ecommerce;
USE ecommerce;

CREATE TABLE products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    weight DECIMAL(10, 2) NOT NULL,
    category VARCHAR(100),
    stock INT DEFAULT 0
);

INSERT INTO products (name, price, weight, category, stock) VALUES
('Laptop Gaming', 1500.00, 2.5, 'Electronics', 10),
('Smartphone', 800.00, 0.5, 'Electronics', 20),
('Mechanical Keyboard', 100.00, 1.2, 'Accessories', 50);