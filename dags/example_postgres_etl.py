from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def hello_etl():
    print("Hello Airflow ETL")

with DAG(
    dag_id="example_postgres_etl",
    start_date=datetime(2024, 1, 1),
    schedule_interval=None,
    catchup=False,
) as dag:

    hello_task = PythonOperator(
        task_id="hello_etl_task",
        python_callable=hello_etl
    )
