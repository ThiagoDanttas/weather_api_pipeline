from datetime import datetime, timedelta
from airflow.decorators import dag, task
from dotenv import load_dotenv

load_dotenv()
from main import Main


@dag(
    dag_id='weather_pipeline', 
    default_args={
        'owner': 'airflow', 
        'depends_on_past': False,
        'retries': 2,
        'retry_delay': timedelta(minutes=5)
    }, 
    description='Pipeline ETL - Clima SP', 
    schedule_interval='0 */1 * * * ', 
    start_date=datetime(2024, 6, 1), 
    catchup=False, 
    tags=['weather']
)

def weather_pipeline():
    
    @task
    def pipeline():
        Main().main()
    
    return pipeline()
    

weather_pipeline()