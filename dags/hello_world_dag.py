from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator

default_args = {
    'owner': 'beginner',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'email_on_failure': False,
    'email_on_retry': False,
    'retry_delay': timedelta(minutes=5),
}

dag = DAG(
    'hello_world_dag',
    default_args=default_args,
    description='A simple hello world DAG',
    schedule_interval=timedelta(days=1),
    catchup=False,
)

def print_hello():
    print("hello from Airflow!")
    return "Hello World"


task1 = PythonOperator(
    task_id='print_hello_python',
    python_callable=print_hello,
    dag=dag
)

task2 = BashOperator(
    task_id='print_hello_bash',
    bash_command='echo "Hello from Bash!"',
    dag=dag
)

task3 = PythonOperator(
    task_id='goodbye',
    python_callable=lambda: print("Goodbye!"),
    dag=dag
)

task1 >> task2 >> task3