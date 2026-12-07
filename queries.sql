-- SQL statements available in the DBeaver scripts for shop.db.
-- SQLite does not keep a history of executed statements; empty scripts are omitted.

-- Creation of the products table
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sku TEXT UNIQUE NOT NULL,
    name TEXT NOT NULL,
    category TEXT,
    brand TEXT,
    price REAL NOT NULL,
    stock INTEGER DEFAULT 0,
    created_at TEXT
);

-- Creation of the orders table
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL,
    customer_name TEXT NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    order_date TEXT DEFAULT CURRENT_TIMESTAMP,
    status TEXT NOT NULL DEFAULT 'new',
    FOREIGN KEY (product_id) REFERENCES products(id)
);
===============================
-- Check the number of products
SELECT COUNT(*) AS total_products
FROM products;

-- Check the number of orders
SELECT COUNT(*) AS total_orders
FROM orders;

-- Look at the first 10 products
SELECT *
FROM products
LIMIT 10;
================================================================================
--Insertion of many products
INSERT INTO products
    (sku, name, category, brand, price, stock, created_at)
VALUES
    ('HP-MON-001', 'HP Monitor', 'Electronics', 'HP', 300.00, 15, DATE('now')),
    ('HP-MOU-002', 'HP Mouse', 'Accessories', 'HP', 50.00, 30, DATE('now')),
    ('CAN-PRI-003', 'Canon Printer', 'Electronics', 'Canon', 250.00, 10, DATE('now'));

--Insertion of one product
INSERT INTO products
    (sku, name, category, brand, price, stock, created_at)
VALUES
    ('TOS-MON-047', 'Toshiba Monitor', 'Electronics', 'Toshiba', 400.00, 15, DATE('now'));
===================================    
--UPDATE with WHERE clause

--UPDATE one of the categories
UPDATE products
SET price=ROUND(price*0.90, 2)
WHERE category= 'Gaming';

--UPDATE one of the products
UPDATE products 
SET price = 500
WHERE sku = 'HP-MON-001';

--UPDATE one of the brands
UPDATE products
SET stock = stock+10
WHERE brand = 'Sony';
============================================================================
--DELETE with WHERE clause
DELETE FROM products
WHERE sku = 'TOS-MON-047';
============================================================================
--SELECT with WHERE clause, ORDER BY, and LIMIT
SELECT
name,
category,
brand,
price
FROM products
WHERE price >100
ORDER BY price DESC
LIMIT 10;

--SELECT with GROUP BY, and HAVING clause
SELECT
category,
COUNT(*)AS total_products,
ROUND(AVG(price), 2) AS average_price
FROM products
GROUP BY category
HAVING COUNT(*)>5;

--SELECT with UPPER and LIKE
SELECT
name,
brand,
price
FROM products
WHERE UPPER(name) LIKE 'Samsung%';

--SELECT with JOIN
SELECT p.category, SUM (o.quantity) as total_quantity
FROM orders o
JOIN products p ON o.product_id=p.id
GROUP BY p.category;
