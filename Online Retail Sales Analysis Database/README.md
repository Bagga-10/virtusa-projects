# Online Retail Sales Analysis Database

## Overview

A comprehensive SQL-based database system designed for analyzing online retail sales data. This project includes complete database schema, sample data, and pre-built analytical queries to extract meaningful insights from sales transactions.

## Project Contents

### Files

- **schema.sql** - Database schema with table definitions and relationships
- **data.sql** - Sample data for customers, products, orders, and order items
- **queries.sql** - Pre-built analytical queries for business insights

## Database Schema

### Tables

#### Customers

Stores customer information.

- `customer_id` (INT, Primary Key) - Unique customer identifier
- `name` (VARCHAR) - Customer name
- `city` (VARCHAR) - Customer city

#### Products

Maintains product catalog.

- `product_id` (INT, Primary Key) - Unique product identifier
- `name` (VARCHAR) - Product name
- `category` (VARCHAR) - Product category (Electronics, Clothing, Grocery)
- `price` (DECIMAL) - Product price (must be > 0)

#### Orders

Records customer orders.

- `order_id` (INT, Primary Key) - Unique order identifier
- `customer_id` (INT, Foreign Key) - References Customers table
- `order_date` (DATE) - Date of the order

#### Order_Items

Tracks individual items within each order.

- `order_id` (INT, Foreign Key) - References Orders table
- `product_id` (INT, Foreign Key) - References Products table
- `quantity` (INT) - Number of items ordered (must be > 0)
- Composite Primary Key: `(order_id, product_id)`

## Included Queries

The `queries.sql` file contains 10 pre-built analytical queries:

1. **Total Revenue** - Calculate overall revenue from all orders
2. **Top 5 Selling Products** - Identify best-selling products by quantity
3. **Most Valuable Customers** - Rank customers by total spending
4. **Monthly Revenue** - Track revenue trends by month
5. **Category-wise Sales** - Analyze revenue by product category
6. **Inactive Customers** - Find customers with no orders
7. **Average Order Value** - Calculate average value per order
8. **Top 3 Cities by Revenue** - Identify high-performing geographic locations
9. **Most Ordered Category** - Determine the most popular product category
10. **Customer Order Frequency** - Count orders per customer

## Setup Instructions

### Prerequisites

- MySQL Server installed and running

### Installation

1. **Create the database:**

   ```sql
   mysql -u root -p < schema.sql
   ```

2. **Insert sample data:**

   ```sql
   mysql -u root -p online_retail < data.sql
   ```

3. **Run analytical queries:**
   ```sql
   mysql -u root -p online_retail < queries.sql
   ```

Alternatively, you can open MySQL Workbench or any SQL client and:

1. Run `schema.sql` to create the database structure
2. Run `data.sql` to populate sample data
3. Run individual queries from `queries.sql` as needed

## Sample Data

The database includes:

- **10 Customers** from major Indian cities (Delhi, Mumbai, Bangalore, etc.)
- **9 Products** across 3 categories:
  - Electronics (iPhone 14, Samsung TV, Laptop)
  - Clothing (T-Shirt, Jeans, Sneakers)
  - Grocery (Rice, Cooking Oil, Biscuits)
- **12 Orders** with multiple items per order

## Key Features

✅ **Relational Schema** - Properly normalized database with foreign key relationships  
✅ **Data Integrity** - Check constraints ensure data quality (positive prices and quantities)  
✅ **Comprehensive Queries** - Ready-to-use analytical queries for business intelligence  
✅ **Scalable Design** - Can handle growth in customers, products, and orders  
✅ **Multi-category Support** - Supports various product categories for analysis

## Use Cases

- Sales performance analysis and reporting
- Customer behavior analysis and segmentation
- Product performance tracking
- Geographic sales analysis
- Revenue forecasting and trend analysis
- Customer lifetime value calculations

## Potential Enhancements

- Add payment method and status columns to Orders
- Implement order status tracking (pending, shipped, delivered)
- Add product ratings and reviews
- Include customer demographic information
- Add inventory/stock management
- Implement order return tracking

## Notes

- All monetary values use DECIMAL(10,2) format for precision
- Current data includes orders from January to June 2024
- Product prices range from ₹300 to ₹80,000
- The database uses Indian city names and currency values as reference data

## Author

Created for retail sales analysis and business intelligence

---

<!-- For questions or modifications, refer to the individual SQL files for detailed schema and query documentation. -->
