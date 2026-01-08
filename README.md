\# FlexiMart Data Architecture Project



\*\*Student Name:\*\* Harshit Mahajan  

\*\*Student ID:\*\*  bitsom\_ba\_25071243

\*\*Email:\*\* Harshitmahajan7351@gmail.com (Used for solving this assignment :Harshit@electorq.com)  

\*\*Course:\*\* Business Analytics with Gen \& Agentic AI  

\*\*Assignment:\*\* Module 2 – AI Data Architecture Design and Implementation  

\*\*Date:\*\* 08/01/2025

---



\## Project Overview



This project demonstrates the complete design and implementation of a data architecture system for FlexiMart, an e-commerce company.  

The project covers data ingestion using an ETL pipeline, relational database design, NoSQL analysis using MongoDB, and data warehouse modeling with analytical queries.



---



\## Repository Structure

fleximart-data-architecture/

│

├── data/

│ ├── customers\_raw.csv

│ ├── products\_raw.csv

│ └── sales\_raw.csv

│

├── part1-database-etl/

│ ├── etl\_pipeline.py

│ ├── schema\_documentation.md

│ ├── business\_queries.sql

│ ├── data\_quality\_report.txt

│ └── requirements.txt

│

├── part2-nosql/

│ ├── nosql\_analysis.md

│ ├── mongodb\_operations.js

│ └── products\_catalog.json

│

├── part3-datawarehouse/

│ ├── star\_schema\_design.md

│ ├── warehouse\_schema.sql

│ ├── warehouse\_data.sql

│ └── analytics\_queries.sql

│

└── README.md



---



\## Technologies Used



\- Python 3.x (pandas, mysql-connector-python)

\- MySQL 8.0

\- MongoDB 6.0

\- SQL

\- GitHub



---



\## Part 1: ETL Pipeline and Relational Database



\- Raw CSV files were extracted using Python.

\- Data cleaning included:

&nbsp; - Removing duplicate records

&nbsp; - Handling missing values

&nbsp; - Standardizing phone numbers and dates

\- Cleaned data was loaded into a MySQL database.

\- Database schema was documented and normalized to Third Normal Form (3NF).

\- SQL business queries were written to analyze customers, products, and sales.



---



\## Part 2: NoSQL Database Analysis (MongoDB)



\- A NoSQL justification report explains why MongoDB is suitable for flexible product data.

\- Product catalog data was stored in JSON format.

\- MongoDB operations include:

&nbsp; - Loading data

&nbsp; - Filtering products

&nbsp; - Review aggregation

&nbsp; - Updating product reviews

&nbsp; - Category-level analysis



---



\## Part 3: Data Warehouse and Analytics



\- A star schema was designed with:

&nbsp; - Fact table: `fact\_sales`

&nbsp; - Dimension tables: `dim\_date`, `dim\_product`, `dim\_customer`

\- Sample warehouse data was inserted.

\- OLAP queries were written to:

&nbsp; - Perform sales drill-down analysis

&nbsp; - Identify top-performing products

&nbsp; - Segment customers by value



---



\## Setup Instructions



\### MySQL Setup



```bash

mysql -u root -p -e "CREATE DATABASE fleximart;"

mysql -u root -p -e "CREATE DATABASE fleximart\_dw;"

Run ETL Pipeline

python part1-database-etl/etl\_pipeline.py



Run SQL Queries

mysql -u root -p fleximart < part1-database-etl/business\_queries.sql

mysql -u root -p fleximart\_dw < part3-datawarehouse/warehouse\_schema.sql

mysql -u root -p fleximart\_dw < part3-datawarehouse/warehouse\_data.sql

mysql -u root -p fleximart\_dw < part3-datawarehouse/analytics\_queries.sql



MongoDB Setup

mongosh < part2-nosql/mongodb\_operations.js



Key Learnings



Learned how to clean and transform real-world data using Python.



Understood relational database design and normalization.



Gained practical experience with MongoDB and NoSQL concepts.



Learned data warehouse modeling and analytical SQL queries.



Challenges Faced



Handling inconsistent data formats in CSV files – solved using pandas transformations.



Understanding star schema concepts – solved through step-by-step implementation.



Submission



This project was developed as an individual( supported by Videos and GPT's) assignment and submitted via GitHub as per course instructions.

All required tasks have been completed and tested successfully.





