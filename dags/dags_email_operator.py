from airflow import DAG
from airflow.providers.smtp.operators.smtp import EmailOperator
import datetime
import pendulum

with DAG(
    dag_id="dags_email_operator",
    schedule="0 0 * * *",
    start_date=pendulum.datetime(2021, 1, 1, tz="Asia/Seoul"),
    catchup=False,
    dagrun_timeout=datetime.timedelta(minutes=60),
) as dag:
    email_t1 = EmailOperator(
        task_id="email_t1",
        to="sucheol4027@penta.co.kr",
        subject="Airflow Email Operator Test",
        html_content="<h3>airflow email operator test</h3>",
    )
