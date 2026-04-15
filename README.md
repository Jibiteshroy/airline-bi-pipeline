# Enterprise Airline Business Intelligence Pipeline

## Project Overview
This project is an end-to-end data engineering and analytics pipeline simulating a real-world airline's operations. It generates realistic flight data, processes it through a cloud data warehouse, and delivers actionable business insights via an interactive executive dashboard. 

The Goal: To identify revenue leakage and operational bottlenecks caused by flight delays and sub-optimal load factors.

## Architecture & Tech Stack
* Data Generation:** Python (`Faker`, `pandas`) simulating 1,000+ realistic flight records.
* Cloud Data Warehouse:** Snowflake (handling storage and SQL-based metric transformations).
* Orchestration:** Apache Airflow (Automated daily ETL jobs).
* Data Visualization:** Power BI (Executive dashboard).

## Key Business Insights Discovered
1.  The JFK Bottleneck:** The DXB-JFK route generates the highest gross revenue ($3.1M) but suffers from a critical 72-minute average delay, risking long-term customer retention.
2.  Fleet Efficiency:** A380 aircraft consistently maintain a 15% higher load factor on long-haul routes (SYD, LHR) compared to B777s, indicating a strong preference or better algorithmic pricing on those routes.
3.  Profitability Threshold:** Flights operating below a 75% load factor with delays exceeding 45 minutes enter a net-negative margin, heavily impacting daily profitability.

## How to Run Locally
1. Clone this repository.
2. Install requirements: `pip install -r requirements.txt`
3. Run data generation: `python notebooks/data_generation.py`
4. Load to Snowflake: `python scripts/load_to_snowflake.py`
5. Open `dashboards/airline_executive_summary.pbix` in Power BI.
