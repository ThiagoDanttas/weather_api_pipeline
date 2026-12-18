import requests
from requests.exceptions import RequestException
from loguru import logger
from pathlib import Path
import json


class Extract:
    
    def get_weather_data(self, url) -> list | dict:

        try:
            response = requests.get(
                url=url, 
                timeout=10
            )
            response.raise_for_status()
        except RequestException as e:
            raise RequestException(f"Error: {e}") from e

        data: dict = response.json() 

        if not response.status_code in  [200, 201]:
            logger.error("Weather api request failed.")
            return []

        if not data:
            logger.warning("No data found from weather api.")
            return []
        
        logger.success("Weather api request successfully.")
        return data
    
    def save_weather_data(self, data: list | dict) -> bool:

        if not isinstance(data, dict):
            logger.warning("No data comes from weather api")
            return False

        output_path = Path(__file__).parent.parent / "data" / "raw" / "weather_data.json"
        output_dir = Path(output_path).parent
        output_dir.mkdir(parents=True, exist_ok=True)

        try:    
            with open(output_path, mode="w", encoding='latin_1') as file:
                json.dump(data, file, indent=4)
            logger.success(f"Extract data raw saved in {output_path}")

        except (OSError, IOError) as e:
            logger.error(f"Extract data raw failed")
            raise type(e)(f"File operation error: {e}") from e
        
        return True
        


