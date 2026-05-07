from unittest.mock import patch
from app.services.weather_api import get_coordinates, get_temperature


# =========================
# TESTE: cidade válida
# =========================
@patch("app.services.weather_api.requests.get")
def test_get_coordinates_success(mock_get):

    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {
        "results": [
            {
                "latitude": -23.55,
                "longitude": -46.63
            }
        ]
    }

    result = get_coordinates("São Paulo")

    assert result == (-23.55, -46.63)


# =========================
# TESTE: cidade inválida
# =========================
@patch("app.services.weather_api.requests.get")
def test_get_coordinates_invalid_city(mock_get):

    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {}

    result = get_coordinates("cidadefake123")

    assert result is None


# =========================
# TESTE: erro na API
# =========================
@patch("app.services.weather_api.requests.get")
def test_get_coordinates_api_error(mock_get):

    mock_get.return_value.status_code = 500

    result = get_coordinates("São Paulo")

    assert result is None


# =========================
# TESTE: temperatura válida
# =========================
@patch("app.services.weather_api.requests.get")
def test_get_temperature_success(mock_get):

    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {
        "current_weather": {
            "temperature": 22.5
        }
    }

    result = get_temperature(-23.55, -46.63)

    assert result == 22.5


# =========================
# TESTE: erro ao buscar temperatura
# =========================
@patch("app.services.weather_api.requests.get")
def test_get_temperature_api_error(mock_get):

    mock_get.return_value.status_code = 500

    result = get_temperature(-23.55, -46.63)

    assert result is None