# Shipment Analysis – Supply Chain Delivery Performance

## Project Overview

This project analyses supply chain shipment data to identify delivery delays, evaluate shipping performance, and understand regional delivery trends.

The objective is to transform raw shipment data into meaningful business insights using Python, MySQL, SQL, and Power BI.

## Business Objectives

- Identify delayed shipments.
- Analyse delivery performance across shipping modes.
- Identify regions with higher delivery delays.
- Understand monthly shipment trends.
- Develop actionable recommendations to improve delivery performance and customer satisfaction.

## Tools & Technologies

- **Python:** Data inspection, cleaning, and transformation.
- **Pandas:** Data manipulation and preprocessing.
- **MySQL:** Data storage and management.
- **SQL:** Business analysis and KPI calculations.
- **Power BI:** Interactive dashboard development.

## Dataset

- Source: DataCo Supply Chain Dataset
- Records: 180,519 order-item records.
- Contains shipment, delivery, geographical, and shipping information.

## Project Workflow

1. **Data Inspection:** Examined dataset structure, columns, missing values, and duplicates using Python.
2. **Data Cleaning:** Removed unnecessary fields, converted date columns, and created delivery delay indicators.
3. **Feature Engineering:** Calculated delivery delay days using actual and scheduled shipping days.
4. **Database Loading:** Created a MySQL database and loaded the cleaned records.
5. **SQL Analysis:** Performed shipment status, delivery delay, regional, shipping mode, and monthly trend analysis.
6. **Power BI Dashboard:** Developed interactive visualizations and KPI cards.

## Key Performance Indicators

- Total Shipment Records
- Delayed Records
- Average Delivery Delay
- On-time/Early Delivery Rate

## Dashboard Features

- Delivery Status Distribution
- Delayed Records by Region
- Delayed Records by Shipping Mode
- Monthly Shipment Trends
- Shipping Mode Filter
- Order Region Filter

## Business Insights

- Identified a substantial proportion of delayed records.
- Compared delayed-record counts across shipping modes.
- Identified regions with higher delayed-record counts.
- Analysed monthly shipment volume trends.
- Recommended improvements in delivery scheduling, logistics monitoring, and regional performance management.

## Business Recommendations

- Investigate shipping modes with high delay rates.
- Evaluate logistics partner performance.
- Improve delivery scheduling and route planning.
- Monitor regional delivery performance.
- Provide proactive delivery updates to customers.

## Project Structure

```text
ShipmentAnalysis/
│
├── data/
│   ├── DataCoSupplyChainDataset.csv
│   ├── DescriptionDataCoSupplyChain.csv
│   └── processed/
│       └── cleaned_shipments.csv
│
├── scripts/
│   ├── 01_data_inspection.py
│   ├── 02_data_cleaning.py
│   └── 03_mysql_loading.py
│
├── sql/
│   └── 04_shipment_analysis.sql
│
├── dashboard/
│   └── Shipment_Analysis_Dashboard.pbix
│
└── README.md
```

## Project Outcome

Developed an end-to-end shipment analytics pipeline integrating Python, MySQL, SQL, and Power BI to analyse delivery performance and generate business insights.
