import json
import time
from pathlib import Path


CACHE_FILE = "weather_cache.json"
CACHE_EXPIRATION = 300  # segundos (5 minutos)


def load_cache():
    """
    Carrega o cache do arquivo JSON.
    """
    if not Path(CACHE_FILE).exists():
        return {}

    try:
        with open(CACHE_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, FileNotFoundError):
        return {}


def save_cache(cache_data):
    """
    Salva os dados no arquivo JSON.
    """
    with open(CACHE_FILE, "w", encoding="utf-8") as file:
        json.dump(cache_data, file, indent=4)


def get_cached_data(key):
    """
    Recupera dados do cache se ainda estiverem válidos.
    """

    cache = load_cache()

    if key not in cache:
        return None

    cached_item = cache[key]

    expiration_time = cached_item["timestamp"] + CACHE_EXPIRATION

    if time.time() > expiration_time:
        # remove cache expirado
        del cache[key]
        save_cache(cache)
        return None

    return cached_item["data"]


def set_cached_data(key, data):
    """
    Armazena dados no cache com timestamp.
    """

    cache = load_cache()

    cache[key] = {
        "timestamp": time.time(),
        "data": data
    }

    save_cache(cache)