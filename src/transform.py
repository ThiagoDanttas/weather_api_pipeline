import pandas as pd
from pandas import DataFrame
from pathlib import Path
from loguru import logger
import json 


class Transform:

    def create_dataframe(self, path_name: Path) -> DataFrame:


        if not path_name.exists():
            logger.error(f"Not found file in {path_name}")
            raise FileNotFoundError(f"File not found: {path_name}")
        
        logger.info(f"Creating dataframe from json file: {path_name}")
        try:
            with open(file=path_name, mode="r") as file:
                data: dict = json.load(file)

        except (OSError, IOError) as e:
            raise type(e)(f"File operation error: {e}") from e

        df: DataFrame = pd.json_normalize(data=data)
        return df

    def normalize_dataframe(self, df: DataFrame) -> DataFrame:

        logger.info("Normalizing weather columns...")
        df_weather: DataFrame = pd.json_normalize(df['weather'].apply(lambda x: x[0]))

        df_weather = df_weather.rename(columns={
            'id': 'weather_id', 
            'main': 'weather_main', 
            'description': 'description',
            'icon': 'weather_icon' 
        })

        df_concat: DataFrame = pd.concat([df_weather, df], axis=1)    
        return df_concat

    def drop_columns(self, df: DataFrame) -> DataFrame:
        
        columns = [
            'weather', 
            'weather_icon',
            'sys.type'
        ]

        logger.info(f'Dropping columns: {[col for col in columns]}')
        df:DataFrame = df.drop(columns=columns)

        return df
