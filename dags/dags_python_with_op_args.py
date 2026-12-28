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
    regist_task = PythonOperator(
        task_id="regist_task",
        python_callable=regist,
        op_args=["홍길동", 20, "서울시", "010-1234-5678"]
    )

    regist_task