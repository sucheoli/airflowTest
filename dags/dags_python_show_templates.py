from airflow import DAG
from airflow.decorators import task
import pendulum
import datetime

with DAG(
    dag_id="dags_python_show_templates",
    schedule="0 0 * * *",
    start_date=pendulum.datetime(2021, 1, 1, tz="Asia/Seoul"),
    catchup=True,
) as dag:
    @task(task_id="python_task_1")
    def show_templates(**kwargs):
        from pprint import pprint
        pprint(kwargs)
    python_task_1 = show_templates()