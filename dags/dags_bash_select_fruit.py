from airflow import DAG
import datetime
import pendulum

from airflow.providers.standard.operators.bash import BashOperator


with DAG(
    dag_id="dags_bash_select_fruit",
    schedule="0 0 * * *",
    start_date=pendulum.datetime(2021, 1, 1, tz="Asia/Seoul"),
    catchup=False,
) as dag:
    t1_orange = BashOperator(
        task_id="t1_orange",
        bash_command= "/opt/airflow/plugins/shell/select_fruit.sh ORANGE",
    )
    t2_apple = BashOperator(
        task_id="t2_apple",
        bash_command= "/opt/airflow/plugins/shell/select_fruit.sh APPLE",
    )
    t3_banana = BashOperator(
        task_id="t3_banana",
        bash_command= "/opt/airflow/plugins/shell/select_fruit.sh BANANA",
    )
    t1_orange >> [t2_apple, t3_banana]