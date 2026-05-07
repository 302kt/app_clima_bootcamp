import requests
from app.utils.cache import get_cached_data, set_cached_data

def get_coordinates(city_name):
    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": city_name,
        "count": 1,
        "language": "pt",
        "format": "json"
    }

    response = requests.get(url, params=params)

    if response.status_code != 200:
        return None

    data = response.json()

    if "results" not in data:
        return None

    city_data = data["results"][0]

    return city_data["latitude"], city_data["longitude"]


def get_temperature(latitude, longitude):

    cache_key = f"{latitude}_{longitude}"

    # tenta buscar no cache
    cached_temperature = get_cached_data(cache_key)

    if cached_temperature is not None:
        print("📦 Dados carregados do cache.")
        return cached_temperature

    # se não existir cache, chama API
    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current_weather": True
    }

    response = requests.get(url, params=params)

    if response.status_code != 200:
        return None

    data = response.json()

    temperature = data["current_weather"]["temperature"]

    # salva no cache
    set_cached_data(cache_key, temperature)

    return temperature