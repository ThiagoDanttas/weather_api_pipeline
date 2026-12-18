from src.extract import Extract
from loguru import logger

# ------------------ EXTRACT -------------------------------------------------------------------------------------
logger.info("Iniciando o pipeline")
url = "https://api.openweathermap.org/data/2.5/weather?q=São Paulo,SP,BR&appid=<API KEY>"
extract = Extract()

logger.info("Getting data from weather api...")
data: list | dict = extract.get_weather_data(url=url)

logger.info("Saving weather api data...")
is_extracted = extract.save_weather_data(data=data)
logger.info("Weather API data extraction completed.")

# ------------------ TRANSFORM -------------------------------------------------------------------------------------
