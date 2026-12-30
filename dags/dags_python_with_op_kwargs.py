from airflow import DAG
import datetime
import pendulum
from airflow.providers.standard.operators.python import PythonOperator
from common.common_func import regist2

with DAG(
    dag_id="dags_python_with_op_kwargs",
    schedule="30 6 * * *",
    start_date=pendulum.datetime(2026, 12, 24, tz="Asia/Seoul"),
    catchup=False,
) as dag:
    regist_task = PythonOperator(
        task_id="regist_task",
        python_callable=regist2,
        op_args=["홍길동", 20, "서울시", "010-1234-5678"],
        op_kwargs={"email": "hong@example.com", "phone": "010-9876-5432"}
    )

    regist_task