from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator
from airflow.decorators import task
from airflow.exceptions import AirflowException
import pendulum

with DAG(
    dag_id = 'dags_trigger_rule_all_done',
    schedule = '0 0 * * *',
    start_date= pendulum.datetime(2026,1,1,tz='Asia/Seoul'),
    catchup=False
) as dag:
    bash_upstream_1 = BashOperator(
        task_id = 'bash_upstream_1',
        bash_command='echo upstream_1'
    )
    # all_done trigger_rule에서 하나가 실패하면 어떤 결과가 나올까?
    @task(task_id = 'python_upstream_1')
    def python_upstream_1():
        raise AirflowException('downstream_1 Exception!') 
    

    @task(task_id='python_upstream_2')
    def python_upstream_2():
        print('정상 처리')

    @task(task_id='python_downstream_1', trigger_rule='all_done')
    def python_downstream_1():
        print('정상 처리')

    [bash_upstream_1, python_upstream_1(), python_upstream_2()] >> python_downstream_1()