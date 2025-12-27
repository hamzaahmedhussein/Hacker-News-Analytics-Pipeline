from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta
from etls.extract import pipeline_runner

default_args = {
    'owner': 'airflow',
    'start_date': datetime(2025, 12, 27),
    'retries': 1,
}

with DAG('hn_cloud_pipeline', default_args=default_args, schedule_interval='@daily', catchup=False) as dag:
    
    task_extract_load = PythonOperator(
        task_id='extract_to_s3',
        python_callable=pipeline_runner
    )
    
    task_dbt_run = BashOperator(
        task_id='dbt_transform',
        bash_command='dbt run --project-dir /opt/airflow/dbt --profiles-dir /opt/airflow/dbt'
    )
    
    task_extract_load >> task_dbt_run