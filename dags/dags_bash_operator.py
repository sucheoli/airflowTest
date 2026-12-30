from airflow import DAG
import datetime
import pendulum

from airflow.providers.standard.operators.bash import BashOperator

with DAG(
    dag_id="dags_bash_operator",
    schedule="0 0 * * *",
    start_date=pendulum.datetime(2021, 1, 1, tz="Asia/Seoul"),
    catchup=False,
) as dag:
    bash_t1 = BashOperator(
        task_id="bash_t1",
        bash_command="echo 'Hello World!'",
    )
    bash_t2 = BashOperator(
        task_id="bash_t2",
        bash_command="echo 'Hello Airflow!'",
    )
    bash_t3 = BashOperator(
        task_id="bash_t3",
        bash_command="echo 'Hello DAG!'",
    )
    bash_t4 = BashOperator(
        task_id="bash_t4",
        bash_command="echo 'Hello Task!'",
    )
    bash_t5 = BashOperator(
        task_id="bash_t5",
        bash_command="echo 'Hello Operator!'",
    )
    bash_t1 >> [bash_t2, bash_t3] >> bash_t4
    bash_t5 >> bash_t4