🏠 Darkom.ma — BI & Data Engineering Pipeline
📌 Context

Darkom.ma is a Moroccan real estate platform that publishes property listings for sale and rent across Morocco.

The raw data is highly heterogeneous and requires a complete data engineering pipeline to transform it into a structured format ready for analytics.

This project builds an end-to-end pipeline from raw CSV data to a BI-ready Data Warehouse and interactive Power BI dashboards.

🔁 Architecture
CSV Source
   ↓
Staging Layer
   ↓
Clean Layer
   ↓
Data Warehouse (bi_schema)
   ↓
Power BI Dashboards


🎯 Objectives

Build a complete data pipeline (ETL)
Transform raw real estate data into analytics-ready datasets
Design a dimensional Data Warehouse
Create interactive dashboards in Power BI

🗂️ Data Layers

1️⃣ Staging Layer
Raw data loaded from darkom_annonces.csv
Temporary storage before processing


2️⃣ Clean Layer
Remove duplicates
Handle missing values
Standardize cities and property types
Treat outliers (price, surface)
Convert data types properly


3️⃣ BI Schema (Warehouse)
Final structured model for analytics
Star/Snowflake schema design
Optimized for Power BI


🧠 Feature Engineering
Price per m²
Property age
Price categories:
Economical
Medium
High standing
Luxury
Surface categories:
Small (< 80 m²)
Medium (80–150 m²)
Large (> 150 m²)
Time features:
Year, Month, Quarter


🏗️ Data Warehouse Model
Fact table: real estate listings (price, surface, etc.)
Dimension tables:
Date dimension
Location (city, district)
Property type
Transaction type

📊 Power BI Dashboards


1️⃣ Global Market Overview
Total listings
Average price
Average surface
Listings by city
Sales vs rentals
Time evolution


2️⃣ Price Analysis
Price distribution
Price per m²
Segment comparison
Price categories


3️⃣ Geographic Analysis
Listings by city
Price heatmap
Top expensive areas
City comparison


4️⃣ Trend Analysis
Price evolution over time
Market volume trends
Seasonal patterns
Year-over-year comparison


🎛️ Filters
City
Property type
Transaction type
Price range
Surface
Date


🛠️ Tech Stack
PostgreSQL
Python (ETL)
Power Query
Power BI
DAX


🚀 Result

A complete end-to-end BI system transforming raw real estate data into actionable insights through interactive dashboards.
