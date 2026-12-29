import json
from datetime import datetime
import collections
import os
from pathlib import Path

import ollama

from service.weather import *
from core.config import *

class Weather:
    def save_weather_data(weather_data: dict, debug: bool = False):
        os.makedirs(CACHE_DIRECTORY, exist_ok=True)
        cache_dir = Path(CACHE_DIRECTORY)
        print(f"{LOG_LEVEL[5]} Opening json file...", end="\r") if debug else None
        with open(cache_dir / "weather_data.json", "w") as json_file:
            print(f"{LOG_LEVEL[5]} Opening json file... Done.") if debug else None
            print(f"{LOG_LEVEL[5]} Saving json in the file...", end="\r") if debug else None
            json.dump(weather_data, json_file, indent=4)
            print(f"{LOG_LEVEL[5]} Saving json in the file... Done.") if debug else None

    def load_weather_data(debug: bool = False) -> dict:
        cache_dir = Path(CACHE_DIRECTORY)
        print(f"{LOG_LEVEL[5]} Opening json file...", end="\r") if debug else None
        with open(cache_dir / "weather_data.json", "r") as json_file:
            print(f"{LOG_LEVEL[5]} Opening json file... Done.") if debug else None
            print(f"{LOG_LEVEL[5]} Extracting json from the file...", end="\r") if debug else None
            weather_data = json.load(json_file)
            print(f"{LOG_LEVEL[5]} Extracting json from the file... Done.") if debug else None

        return weather_data

    def _get_todays_min_max_temperature(weather_data: dict, debug: bool = False) -> tuple[float, str, float, str]:
        print(f"{LOG_LEVEL[5]} Extracting today's hours from the weather data...", end='\r') if debug else None
        all_hours = weather_data['hourly']['time']
        todays_hours = []
        for i in all_hours:
            if i.split('T')[0] == datetime.now().strftime('%Y-%m-%d'):
                todays_hours.append(i)
        print(f"{LOG_LEVEL[5]} Extracting today's hours from the weather data... Done.") if debug else None

        print(f"{LOG_LEVEL[5]} Extracting today's temperature from the weather data with today's hours...", end='\r') if debug else None
        temperature_list = weather_data['hourly']['temperature_2m']
        start_index = all_hours.index(todays_hours[0])
        end_index = all_hours.index(todays_hours[-1])
        todays_temperature = temperature_list[start_index:end_index + 1]
        print(f"{LOG_LEVEL[5]} Extracting today's temperature from the weather data with today's hours... Done.") if debug else None

        print(todays_hours)
        print(temperature_list)

        max_todays_temperature = max(todays_temperature)
        min_todays_temperature = min(todays_temperature)
        max_todays_temperature_hour = todays_hours[todays_temperature.index(max_todays_temperature)]
        min_todays_temperature_hour = todays_hours[todays_temperature.index(min_todays_temperature)]

        return max_todays_temperature, max_todays_temperature_hour, min_todays_temperature, min_todays_temperature_hour

    def _get_todays_global_weathercode(weather_data: dict, debug: bool = False) -> int:
        print(f"{LOG_LEVEL[5]} Extracting today's hours from the weather data...", end='\r') if debug else None
        all_hours = weather_data['hourly']['time']
        todays_hours = []
        for i in all_hours:
            if i.split('T')[0] == datetime.now().strftime('%Y-%m-%d'):
                todays_hours.append(i)
        print(f"{LOG_LEVEL[5]} Extracting today's hours from the weather data... Done.") if debug else None

        print(f"{LOG_LEVEL[5]} Extracting today's weathercodes from the weather data...", end='\r') if debug else None
        todays_weathercodes_list = weather_data['hourly']['weathercode']
        start_index = all_hours.index(todays_hours[0])
        end_index = all_hours.index(todays_hours[-1])
        todays_weathercodes = todays_weathercodes_list[start_index:end_index + 1]

        global_weathercode = collections.Counter(todays_weathercodes).most_common(1)[0][0]

        return global_weathercode

class Dump:
    def morning_dump(weather_data: dict, debug: bool = False):
        global_weathercode = Weather._get_todays_global_weathercode(weather_data, debug=debug)
        max_temperature, max_temperature_hour, min_temperature, min_temperature_hour = Weather._get_todays_min_max_temperature(weather_data, debug=debug)
        print(f"{LOG_LEVEL[5]} Formating system prompt with real values...") if debug else None
        if TRANSLATION_IN_SYSTEM_PROMPT:
            translation_rule = f'- Write the response into the language of {COUNTRYCODES_DICT[os.getenv("USER_COUNTRYCODE")]}'
        else:
            translation_rule = ''
        formated_system_prompt = SYSTEM_PROMPT.format(
            username = os.getenv("USERNAME"),
            user_city = os.getenv("USER_CITY"),
            user_country = COUNTRYCODES_DICT[os.getenv("USER_COUNTRYCODE")],
            date = datetime.now().strftime("%d/%m/%Y"),
            iso_weekday = datetime.now().isoweekday(),
            global_weather = WEATHERCODES_DICT[global_weathercode],
            max_temperature = max_temperature,
            max_temperature_hour = max_temperature_hour,
            min_temperature = min_temperature,
            min_temperature_hour = min_temperature_hour,
            translation_rule = translation_rule
        )
        print(formated_system_prompt)
        print(f"{LOG_LEVEL[5]} Formating system prompt with real values... Done.") if debug else None
        print(f"{LOG_LEVEL[5]} Generating message with ollama...") if debug else None
        response: ollama.ChatResponse = ollama.chat(
            model=TEXT2TEXT_MODEL,
            messages=[
                {
                    'role':'user',
                    'content':formated_system_prompt
                }
            ]
        )
        print(response.message.content)
        print(f"{LOG_LEVEL[5]} Generating message with ollama... Done.") if debug else None
        if ADDITIONAL_TRANSLATION:
            print(f"{LOG_LEVEL[5]} Formating translate prompt with real values...", end='\r') if debug else None
            formated_translation_prompt = TRANSLATION_PROMPT.format(
                user_country = COUNTRYCODES_DICT[os.getenv("USER_COUNTRYCODE")],
                original_prompt = response.message.content
            )
            print(f"{LOG_LEVEL[5]} Formatting translate prompt with real values... Done.") if debug else None
            print(f"{LOG_LEVEL[5]} Translating message with ollama...", end='\r') if debug else None
            response: ollama.ChatResponse = ollama.chat(
                model=TRANSLATION_MODEL if TRANSLATION_MODEL else TEXT2TEXT_MODEL,
                messages=[
                    {
                        'role':'user',
                        'content':formated_translation_prompt
                    }
                ]
            )
            print(f"{LOG_LEVEL[5]} Translating message with ollama... Done.") if debug else None
        print(f"{LOG_LEVEL[5]} Sending final message to ntfy...") if debug else None
        url = os.getenv('NTFY_CHANNEL')
        token = os.getenv('NTFY_TOKEN')
        headers = {
            "Authorization": f"Bearer {token}",
            "Title" : "Morning Dump - DayDump"
        }
        r = requests.post(url, response.message.content, headers=headers)
        print(f"{LOG_LEVEL[5]} Response : \n {r.json()}")
        print(f"{LOG_LEVEL[5]} Sending final message to ntfy... Done. Status code : {r.status_code}", end='\n') if debug else None