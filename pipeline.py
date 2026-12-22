from src.extract import Extract
from src.transform import Transform
from src.load import Load
from configs.settings import Settings

import os
from loguru import logger
from dotenv import load_dotenv
from pathlib import Path
load_dotenv()

class Pipeline():
    def __init__(self):
        self.settings = Settings()
        self.extract = Extract()
        self.transform = Transform()
        self.load = Load()
        self.path_weather_file: Path = Path(__file__).cwd() / 'data' / 'raw' / 'weather_data.json'

    def run(self):
        logger.info("Starting pipeline...")
        
        # ------------------ EXTRACT -------------------------------------------------------------------------------------
        logger.info("Initializing extract task")
        url = f"{os.getenv("WEATHER_API_URL_BASE")}{os.getenv("WEATHER_API_KEY")}"
        
        logger.info("Getting data from weather api...")
        data: list | dict = self.extract.get_weather_data(url=url)

        logger.info("Saving weather api data...")
        self.extract.save_weather_data(data=data)
        logger.info("Weather API data extraction completed.")

        # ------------------ TRANSFORM -------------------------------------------------------------------------------------
        logger.info("Initializing transform task")
        df = self.transform.create_dataframe(self.path_weather_file)
        df = self.transform.normalize_dataframe(df)
        df = self.transform.drop_columns(df)
        df_transform = self.transform.transfom_columns_name(df)
        logger.info("Tranform task completed.")

        # ------------------ LOAD -------------------------------------------------------------------------------------
        logger.info("Initializing load task")
        self.load.load_data_weather(table_name=self.settings.table, df=df_transform)
        logger.info("Load task completed.")
        

