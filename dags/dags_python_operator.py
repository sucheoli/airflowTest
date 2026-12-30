from airflow import DAG
import datetime
import pendulum
import random

from airflow.providers.standard.operators.python import PythonOperator
from airflow.providers.standard.operators.bash import BashOperator

with DAG(
    dag_id="dags_python_operator",
    schedule="30 6 * * *",
    start_date=pendulum.datetime(2026, 12, 24, tz="Asia/Seoul"),
    catchup=False,
) as dag:
    def select_fruit():
        fruit = ["apple", "banana", "orange"]
        rand_int = random.randint(0, 2)
        print (fruit[rand_int])
    py_t1 = PythonOperator(
        task_id="py_t1",
        python_callable=select_fruit,
    )
    t2 = BashOperator(
        task_id="t2",
        bash_command="echo 'Hello World!'",
    )
    py_t1 >> t2