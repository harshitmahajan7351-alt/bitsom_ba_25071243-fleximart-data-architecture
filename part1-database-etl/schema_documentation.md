\# FlexiMart Database Schema Documentation



\## 1. Overview

This document describes the relational database schema designed for the FlexiMart e-commerce system.  

The database is used to store customer, product, and sales-related information in a structured format to support reporting and analysis.



The database follows relational database principles and is normalized to reduce redundancy and maintain data consistency.



---



\## 2. Entity Descriptions



\### ENTITY: customers

\*\*Purpose:\*\*  

Stores information about customers who register and place orders on the FlexiMart platform.



\*\*Attributes:\*\*

\- customer\_id: Unique identifier for each customer (Primary Key)

\- first\_name: Customer's first name

\- last\_name: Customer's last name

\- email: Customer's email address (must be unique)

\- phone: Customer's contact number

\- city: City where the customer resides

\- registration\_date: Date when the customer registered



---



\### ENTITY: products

\*\*Purpose:\*\*  

Stores information about products available for sale on the FlexiMart platform.



\*\*Attributes:\*\*

\- product\_id: Unique identifier for each product (Primary Key)

\- product\_name: Name of the product

\- category: Category of the product (e.g., Electronics, Fashion)

\- price: Price of the product

\- stock\_quantity: Number of units available in stock



---



\### ENTITY: orders

\*\*Purpose:\*\*  

Stores order-level information for each purchase made by a customer.



\*\*Attributes:\*\*

\- order\_id: Unique identifier for each order (Primary Key)

\- customer\_id: Identifier of the customer who placed the order (Foreign Key)

\- order\_date: Date on which the order was placed

\- total\_amount: Total value of the order

\- status: Current status of the order (Completed, Pending, Cancelled)



---



\### ENTITY: order\_items

\*\*Purpose:\*\*  

Stores detailed information about individual products included in each order.



\*\*Attributes:\*\*

\- order\_item\_id: Unique identifier for each order item (Primary Key)

\- order\_id: Identifier of the related order (Foreign Key)

\- product\_id: Identifier of the purchased product (Foreign Key)

\- quantity: Number of units purchased

\- unit\_price: Price per unit at the time of purchase

\- subtotal: Total price for this item (quantity × unit\_price)



---



\## 3. Relationships



\- One customer can place many orders  

&nbsp; Relationship: customers → orders (One-to-Many)



\- One order can contain many order items  

&nbsp; Relationship: orders → order\_items (One-to-Many)



\- One product can appear in many order items  

&nbsp; Relationship: products → order\_items (One-to-Many)



These relationships ensure data integrity using foreign keys.



---



\## 4. Normalization Explanation (Third Normal Form – 3NF)



The FlexiMart database is designed in Third Normal Form (3NF) to eliminate data redundancy and maintain data integrity.



Each table has a primary key that uniquely identifies each record. All non-key attributes in a table depend only on the primary key and not on any other non-key attribute. For example, customer details such as name, email, and city depend only on customer\_id and are stored only in the customers table.



There are no transitive dependencies in the database. Product details are stored separately in the products table, and order-related data is split between orders and order\_items tables. This separation avoids duplication of product and customer information across multiple orders.



The design prevents update anomalies by ensuring that customer or product information needs to be updated in only one place. Insert anomalies are avoided because new customers or products can be added without requiring an order. Delete anomalies are avoided because deleting an order does not remove customer or product information.



Thus, the schema satisfies all conditions of Third Normal Form.



---



\## 5. Sample Data Representation



\### customers (Sample)

| customer\_id | first\_name | last\_name | email                     | city       |

|------------|------------|-----------|---------------------------|------------|

| 1          | Rahul      | Sharma    | rahul.sharma@gmail.com    | Bangalore  |

| 2          | Priya      | Patel     | priya.patel@yahoo.com     | Mumbai     |



---



\### products (Sample)

| product\_id | product\_name        | category     | price  |

|-----------|---------------------|--------------|--------|

| 1         | Samsung Galaxy S21  | Electronics  | 45999  |

| 2         | Nike Running Shoes  | Fashion      | 3499   |



---



\### orders (Sample)

| order\_id | customer\_id | order\_date | total\_amount | status     |

|---------|-------------|------------|--------------|------------|

| 101     | 1           | 2024-01-15 | 45999        | Completed  |



---



\### order\_items (Sample)

| order\_item\_id | order\_id | product\_id | quantity | subtotal |

|--------------|----------|------------|----------|----------|

| 1            | 101      | 1          | 1        | 45999    |



---



