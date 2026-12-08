import requests
from core.config import LOG_LEVEL

class openMeteoApi:
    def get_coordinate_and_timezone(city: str, country_code: str, debug: bool = False) -> tuple[float, float, str]:
        print(f"{LOG_LEVEL[5]} Fetching GPS data from Open-Meteo...", end='\r') if debug else None
        response = requests.get(f'https://geocoding-api.open-meteo.com/v1/search?name={city}&country={country_code}&count=1')
        print(f"{LOG_LEVEL[5]} Fetching GPS data from Open-Meteo... Done.") if debug else None

        print(f"{LOG_LEVEL[5]} Extracting coordinates and timezone from the response...", end='\r') if debug else None
        data = response.json()
        latitude = data['results'][0]['latitude']
        longitude = data['results'][0]['longitude']
        timezone = data['results'][0]['timezone']
        print(f"{LOG_LEVEL[5]} Extracting coordinates and timezone from the response... Done.", end='\n') if debug else None
        print(f"{LOG_LEVEL[5]} Latitude = " + str(latitude)) if debug else None
        print(f"{LOG_LEVEL[5]} Longitude = " + str(longitude)) if debug else None

        return latitude, longitude, timezone

    def get_weather_data(latitude: float, longitude: float, timezone: str, debug: bool = False) -> dict:
        print(f"{LOG_LEVEL[5]} Fetching weather data from Open-Meteo...", end='\r') if debug else None
        response = requests.get(f'https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&hourly=temperature_2m,weathercode&timezone={timezone}')
        print(f"{LOG_LEVEL[5]} Fetching weather data from Open-Meteo... Done.") if debug else None

        return response.json()

if __name__ == "__main__":
    a, b, c = openMeteoApi.get_coordinate_and_timezone('Tourcoing', 'FR', debug=True)
    print(openMeteoApi.get_weather_data(a, b, c, debug=True))