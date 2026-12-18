from .exceptions import ConfigError
import os 
from loguru import logger
from dotenv import load_dotenv
load_dotenv()

def _required(name: str) -> str:
    value = os.getenv(name)

    if not value:
        logger.error(f"Falha ao encontrar a variável de ambiente obrigatória: {name}")
        raise ConfigError(f"Variável de ambiente obrigatória ausente: {name}.")
    return value


class Settings:
        weather_api_key = _required("WEATHER_API_KEY")
        weather_api_url_base = _required("WEATHER_API_URL_BASE")
        

