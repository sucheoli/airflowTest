from airflow import DAG
from airflow.decorators import task
import pendulum
import datetime

with DAG(
    dag_id="dags_python_with_xcom_eg2",
    schedule="30 6 * * *",
    start_date=pendulum.datetime(2021, 1, 1, tz="Asia/Seoul"),
    catchup=False,
) as dag:
    @task(task_id = 'xcom_push_by_return')
    def xcom_push_result(**kwargs):
        transaction_value = 'status Good'
        return transaction_value
    
    @task(task_id='xcom_pull_1')
    def xcom_pull_1(status, **kwargs):
        print(status)

    @task(task_id='xcom_pull_2')
    def xcom_pull_2(**kwargs):
        ti = kwargs['ti']
        pull_value = ti.xcom_pull(key = 'return_value', task_ids = 'xcom_push_by_return')
        print(pull_value)
        
    py_xcom_push_return = xcom_push_result()
    xcom_pull_2(py_xcom_push_return)
    py_xcom_push_return >> xcom_pull_1()