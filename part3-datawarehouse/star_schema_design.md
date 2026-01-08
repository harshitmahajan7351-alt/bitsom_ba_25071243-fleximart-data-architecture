Star Schema Design – FlexiMart Data Warehouse



Section 1: Schema Overview



The FlexiMart data warehouse follows a star schema design to support analytical reporting and historical sales analysis.



FACT TABLE: fact\_sales

\*\*Grain:\*\*  

One row per product per order line item.



\*\*Business Process:\*\*  

Sales transactions.



\*\*Measures (Numeric Facts):\*\*

\- quantity\_sold: Number of units sold

\- unit\_price: Price per unit at the time of sale

\- discount\_amount: Discount applied on the product

\- total\_amount: Final sales amount (quantity × unit\_price − discount)



\*\*Foreign Keys:\*\*

\- date\_key → dim\_date

\- product\_key → dim\_product

\- customer\_key → dim\_customer



DIMENSION TABLE: dim\_date

\*\*Purpose:\*\*  

Used for time-based analysis and reporting.



\*\*Type:\*\*  

Conformed dimension.



\*\*Attributes:\*\*

\- date\_key (PK): Surrogate key in YYYYMMDD format

\- full\_date: Actual calendar date

\- day\_of\_week: Name of the day

\- day\_of\_month: Day number in the month

\- month: Month number (1–12)

\- month\_name: Month name

\- quarter: Quarter (Q1–Q4)

\- year: Year

\- is\_weekend: Indicates whether the date is a weekend



---



\### DIMENSION TABLE: dim\_product

\*\*Purpose:\*\*  

Stores descriptive information about products.



\*\*Attributes:\*\*

\- product\_key (PK): Surrogate key

\- product\_id: Business product identifier

\- product\_name: Name of the product

\- category: Product category

\- subcategory: Product subcategory

\- unit\_price: Standard unit price



&nbsp;DIMENSION TABLE: dim\_customer

\*\*Purpose:\*\*  

Stores descriptive information about customers.



\*\*Attributes:\*\*

\- customer\_key (PK): Surrogate key

\- customer\_id: Business customer identifier

\- customer\_name: Full name of the customer

\- city: City of residence

\- state: State of residence

\- customer\_segment: Segment classification (e.g., High, Medium, Low)



Section 2: Design Decisions (≈150 words)



The star schema is designed at the transaction line-item level to ensure maximum analytical flexibility. This granularity allows detailed analysis such as product-level sales, customer purchasing behavior, and time-based trends. By storing one record per product per order, the data warehouse supports accurate aggregation and drill-down analysis.



Surrogate keys are used instead of natural keys to improve performance and maintain consistency across historical data. Natural keys such as customer\_id or product\_id may change over time, but surrogate keys remain stable and simplify joins between fact and dimension tables.



This design supports both drill-down and roll-up operations. Analysts can roll up data to higher levels such as monthly or yearly sales, or drill down to specific products, customers, or individual dates. The separation of facts and dimensions also ensures faster query performance and simplified reporting.





Section 3: Sample Data Flow



\*\*Source Transaction:\*\*  

Order #101, Customer "John Doe", Product "Laptop", Quantity: 2, Price: 50,000



\*\*Data Warehouse Representation:\*\*



\*\*fact\_sales\*\*







\*\*dim\_date\*\*



\*\*dim\_product\*\*



\*\*dim\_customer\*\*



This shows how transactional data is transformed into a structured format suitable for analytical reporting.



