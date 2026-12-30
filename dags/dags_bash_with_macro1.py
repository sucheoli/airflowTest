from airflow import DAG
import pendulum
from airflow.providers.standard.operators.bash import BashOperator

with DAG(
    dag_id="dags_bash_with_macro1",
    schedule="10 0 L * *",
    start_date=pendulum.datetime(2021, 1, 1, tz="Asia/Seoul"),
    catchup=False,
) as dag:
    # START DATE: 전월 말일, END DATE: 1일전
    bash_t1 = BashOperator(
        task_id="bash_t1",
        env = {'START_DATE':'{{ data_interval_start.in_timezone("Asia/Seoul") | ds }}',
               'END_DATE':'{{ (data_interval_end.in_timezone("Asia/Seoul") - macros.dateutil.relativedelta.relativedelta(days=1)) | ds  }}'
        },
        bash_command = 'echo "Start date is $START_DATE and End date is $END_DATE."'
    )