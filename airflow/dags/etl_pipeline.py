# File: airflow/dags/etl_pipeline.py
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import os

# We use Python to trigger the system's Python to run the scripts.
# In a real production environment, you'd use absolute paths here.
def run_data_generation():
    os.system("python ../../notebooks/data_generation.py")

def run_snowflake_loader():
    os.system("python ../../scripts/load_to_snowflake.py")

# Define the schedule and rules for the pipeline
with DAG(
    dag_id="airline_daily_etl",
    start_date=datetime(2024, 1, 1),
    schedule_interval="@daily", # Runs once every midnight
    catchup=False,
    tags=['airline', 'etl']
) as dag:

    # Task 1: Generate the new data
    extract_task = PythonOperator(
        task_id="generate_flight_data",
        python_callable=run_data_generation
    )

    # Task 2: Push it to the cloud warehouse
    load_task = PythonOperator(
        task_id="load_data_to_snowflake",
        python_callable=run_snowflake_loader
    )

    # The Orchestration Logic: Task 1 must succeed BEFORE Task 2 starts
    extract_task >> load_task