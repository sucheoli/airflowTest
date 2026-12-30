from airflow import DAG
import datetime
from common.common_func import get_sftp
from airflow.providers.standard.operators.python import PythonOperator
import pendulum

with DAG(
    dag_id="dags_python_import_func",
    schedule="30 6 * * *",
    start_date=pendulum.datetime(2026, 12, 24, tz="Asia/Seoul"),
    catchup=False,
) as dag:
    get_sftp_task = PythonOperator(
        task_id="get_sftp_task",
        python_callable=get_sftp,
    )