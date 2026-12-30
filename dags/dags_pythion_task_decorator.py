from airflow import DAG
import pendulum
from airflow.providers.standard.decorators import task

with DAG(
    dag_id="dags_pythion_task_decorator",
    schedule="0 0 * * *",
    start_date=pendulum.datetime(2021, 1, 1, tz="Asia/Seoul"),
    catchup=False,
) as dag:
    @task(task_id="python_task_1")
    def print_context(some_input):
        print(some_input)
    
    python_task_1 = print_context("Hello, World!")