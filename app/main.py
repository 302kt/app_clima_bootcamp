from app.services.weather_api import get_coordinates, get_temperature
from app.cli.input_handler import get_city
from app.utils.formatter import format_temperature


def main():
    city = get_city()

    coordinates = get_coordinates(city)

    if not coordinates:
        print("❌ Cidade não encontrada.")
        return

    latitude, longitude = coordinates

    temperature = get_temperature(latitude, longitude)

    if temperature is None:
        print("❌ Erro ao buscar temperatura.")
        return

    print(format_temperature(city, temperature))


if __name__ == "__main__":
    main()