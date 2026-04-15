-- Customers
INSERT INTO Customers (name, city) VALUES
('Amit Sharma', 'Delhi'),
('Priya Singh', 'Mumbai'),
('Rahul Verma', 'Bangalore'),
('Sneha Kapoor', 'Delhi'),
('Arjun Mehta', 'Chennai'),
('Neha Gupta', 'Kolkata'),
('Vikas Yadav', 'Lucknow'),
('Anjali Das', 'Pune'),
('Rohit Jain', 'Jaipur'),
('Karan Malhotra', 'Delhi');


-- Products
INSERT INTO Products (name, category, price) VALUES
('iPhone 14', 'Electronics', 80000),
('Samsung TV', 'Electronics', 50000),
('Laptop', 'Electronics', 70000),
('T-Shirt', 'Clothing', 1000),
('Jeans', 'Clothing', 2000),
('Sneakers', 'Clothing', 3000),
('Rice Bag', 'Grocery', 1500),
('Cooking Oil', 'Grocery', 1200),
('Biscuits Pack', 'Grocery', 300);


-- Orders
INSERT INTO Orders (customer_id, order_date) VALUES
(1, '2024-01-10'),
(2, '2024-01-15'),
(3, '2024-02-05'),
(1, '2024-02-20'),
(4, '2024-03-01'),
(5, '2024-03-12'),
(6, '2024-03-25'),
(2, '2024-04-05'),
(7, '2024-04-18'),
(8, '2024-05-02'),
(9, '2024-05-15'),
(10, '2024-06-01');


-- Order Items
INSERT INTO Order_Items (order_id, product_id, quantity) VALUES
(1, 1, 1),
(1, 4, 2),
(2, 2, 1),
(2, 5, 1),
(3, 3, 1),
(3, 7, 2),
(4, 1, 1),
(4, 6, 1),
(5, 8, 2),
(5, 9, 3),
(6, 2, 1),
(6, 4, 2),
(7, 7, 1),
(8, 3, 1),
(8, 5, 2),
(9, 6, 1),
(10, 1, 1),
(10, 9, 2),
(11, 2, 1),
(12, 4, 3);