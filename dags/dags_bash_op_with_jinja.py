from airflow import DAG
import datetime
import pendulum
from airflow.providers.standard.operators.bash import BashOperator
from jinja2 import Template

with DAG(
    dag_id="dags_bash_op_with_jinja",
    schedule="0 0 * * *",
    start_date=pendulum.datetime(2021, 1, 1, tz="Asia/Seoul"),
    catchup=False,
) as dag:
    bash_t1 = BashOperator(
        task_id="bash_t1",
        bash_command = 'echo "End date is {{ data_interval_end }}."'
    )
    bash_t2 = BashOperator(
        task_id="bash_t2",
        env = {'START_DATE': '{{ data_interval_start | ds}}', 'END_DATE': '{{ data_interval_end | ds}}'},
        bash_command = 'echo "Start date is $START_DATE and End date is $END_DATE."'
    )
    bash_t1 >> bash_t2