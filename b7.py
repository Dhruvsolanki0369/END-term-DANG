
import pendulum
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator

def notify():
    print("Backup complete")

india_tz = pendulum.timezone("Asia/Kolkata")

with DAG(
    dag_id="daily_backup",
    start_date=pendulum.datetime(2026, 12, 7, tz="Asia/Kolkata"),
    schedule="30 23 * * *",
    catchup=False
) as dag:

    export_data = BashOperator(
        task_id="export_data",
        bash_command='echo "Exporting data"'
    )

    notify_task = PythonOperator(
        task_id="notify",
        python_callable=notify
    )

    export_data >> notify_task
