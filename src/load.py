from sqlalchemy import create_engine, text
from urllib.parse import quote_plus
import pandas as pd
from pandas import DataFrame
from loguru import logger
from dotenv import load_dotenv
from configs.settings import Settings
load_dotenv()

class Load:
    
    def __init__(self):
        self.settings = Settings()
        
    def get_engine(self):
        return create_engine(
            f"postgresql+psycopg2://{self.settings.user}:{quote_plus(self.settings.password)}@{self.settings.host}:5432/{self.settings.database}"
        )

    def load_data_weather(self, table_name: str, df: DataFrame):
        engine = self.get_engine()
        rows_inserted = df.to_sql(
            name=table_name,
            con=engine,
            if_exists='append',
            index=False
        )
        logger.info(f"Loaded data successfully. Rows inserted: {rows_inserted}")

        df_check = pd.read_sql(
            f'''SELECT * 
            FROM {table_name}''', con=engine
        )
        logger.info(f"Total registers: {len(df_check)}\n")