from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

default_args = {
    "owner":"airflow",
    "retries":2,
    "retry_delay":timedelta(minutes=5),
    "email_on_failure":False
}

dag = DAG(
    "churn_weekly_pipeline",
    default_args=default_args,
    schedule_interval="0 6 * * 1",
    start_date=datetime(2025,1,1),
    catchup=False,
    doc_md="Operational risk analytics weekly churn pipeline."
)

def task(name):
    print(f"Running {name}")

tasks = []
names = [
    "ingest_raw_data","clean_data","transform_features",
    "load_to_postgres","run_eda",
    "segment_customers","generate_pdf_report"
]

for n in names:
    tasks.append(PythonOperator(
        task_id=n,
        python_callable=lambda n=n: task(n),
        dag=dag
    ))

for i in range(len(tasks)-1):
    tasks[i] >> tasks[i+1]
