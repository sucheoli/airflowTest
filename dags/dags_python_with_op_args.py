from airflow import DAG
import datetime
import pendulum
from airflow.operators.python import PythonOperator
from common.common_func import regist   
from airflow.decorators import task

with DAG(
    dag_id="dags_python_with_op_args",
    schedule="30 6 * * *",
    start_date=pendulum.datetime(2026, 12, 24, tz="Asia/Seoul"),
    catchup=False,
) as dag:
    @task(task_id="python_task_1")
    def regist(name, age, *args):
        print(f'name: {name}')
        print(f'age: {age}')
        print(f'etc: {args}')

    py_task_1 = regist("홍길동", 30, "서울시", "010-1234-5678")
    