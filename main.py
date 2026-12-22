import threading
import os
import time
from datetime import datetime
import shlex
import subprocess
from pathlib import Path

from dotenv import load_dotenv
import pyfiglet
from contsys import Cmd
from tqdm import tqdm
from prompt_toolkit import PromptSession
from prompt_toolkit.history import FileHistory
import requests

from core.logic import *
from core.config import *
from service.weather import *

def morning_dump_thread():
    while True:
        if stop_event.is_set():
            break

        if ((datetime.now().hour == 8
             and datetime.now().minute == 0
             and datetime.now().second == 0)
            or trigger.is_set()):
            latitude, longitude, timezone = openMeteoApi.get_coordinate_and_timezone(os.getenv("USER_CITY"), os.getenv("USER_COUNTRYCODE"))
            weather_data = openMeteoApi.get_weather_data(latitude, longitude, timezone, debug = trigger.is_set())
            if 'error' not in weather_data:
                Weather.save_weather_data(weather_data, debug = trigger.is_set())
            else:
                weather_data = Weather.load_weather_data(debug = trigger.is_set())
                threading.Thread(target=actualize_weather_data_in_30m).start()
            Dump.morning_dump(weather_data, debug = trigger.is_set())
            trigger.clear()
            success.set()

        time.sleep(1)

def actualize_weather_data_in_30m():
    time.sleep(1800)
    latitude, longitude, timezone = openMeteoApi.get_coordinate_and_timezone(os.getenv("USER_CITY"), os.getenv("USER_COUNTRYCODE"))
    weather_data = openMeteoApi.get_weather_data(latitude, longitude, timezone)
    if 'error' not in weather_data:
        Weather.save_weather_data(weather_data)
    else:
        threading.Thread(target=actualize_weather_data_in_30m).start()

stop_event = threading.Event()
trigger = threading.Event()
success = threading.Event()

def pull_model(model):
    with tqdm(
        total=100,
        desc=f"{LOG_LEVEL[2]} Pulling {model}",
        unit="%",
        bar_format="{l_bar}{bar} {percentage:3.0f}%"
    ) as bar:
        last_percent = 0

        for progress in ollama.pull(model, stream = True):
            if progress.get("total") and progress.get("completed"):
                percent = int(progress["completed"] / progress["total"] * 100)

                if percent > last_percent:
                    bar.update(percent - last_percent)
                    last_percent = percent
    print(f"{LOG_LEVEL[0]} {model} is pulled.")

def check_version():
    actual_version_sha = subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    r = requests.get("https://api.github.com/repos/G-Azon/DayDump/commits")
    github_commit_log = r.json()

    if not actual_version_sha == github_commit_log[0]['sha']:
        try:
            i = 0
            while True:
                if actual_version_sha == github_commit_log[i]['sha']:
                    break
                else:
                    i += 1
            print(f"{LOG_LEVEL[4]} Your version is {i} commits behind. Please update.")
        except IndexError:
            print(f"{LOG_LEVEL[2]} We couldn't determine whether your version is up to date.")

def main():
    Cmd.clear()
    load_dotenv(override=True)
    USERNAME = os.getenv('USERNAME')

    pull_model(TEXT2TEXT_MODEL)
    pull_model(TRANSLATION_MODEL) if TRANSLATION_MODEL else None

    session = PromptSession(
        history=FileHistory(
            str(Path(__file__).resolve().parent / ".history")
        )
    )

    if not threading.Thread(target=morning_dump_thread).is_alive():
        threading.Thread(target=morning_dump_thread).start()

    url = os.getenv('NTFY_CHANNEL')
    token = os.getenv('NTFY_TOKEN')
    headers = {
        "Authorization": f"Bearer {token}",
        "Title" : "Setup - DayDump"
    }
    requests.post(url, f"DayDump is set on this channel for {USERNAME}", headers=headers)

    print(pyfiglet.figlet_format('DayDump', 'standard'))
    check_version()
    print(f"{LOG_LEVEL[2]} Type 'help' to see the list of available commands.")

    while True:
        command = shlex.split(session.prompt(f'{USERNAME}-DayDump_console>'))

        if not command:
            continue

        if command[0] == 'morning_dump':
            start_time = time.time()
            trigger.set()
            success.wait()
            print(f"{LOG_LEVEL[0]} {command[0]} executed in {round(time.time() - start_time, 3)}s")
            success.clear()

        elif command[0] == 'help':
            print("Available commands :")
            print("- morning_dump : Start the dump of the morning")
            print("- cleanup : Delete unused ai model from your computer")
            print("- lsvar: List all variables currently in memory. Use '--all' to include every variable.")
            print("- help : Show this message")
            print("- clear : Clear the console")
            print("- reload : Reload the script (use this after editing the code to apply changes)")

        elif command[0] == 'cleanup':
            if '--undo' in command:
                for model in removed_list:
                    pull_model(model)
                print(f"{LOG_LEVEL[0]} Recovered {len(removed_list)} models : {removed_list}")
                continue

            local_model = ollama.list().model_dump()
            removed_list = []
            for model in local_model['models']:
                name_model = model['model']
                if name_model not in [TEXT2TEXT_MODEL, TRANSLATION_MODEL]:
                    removed_list.append(name_model)
                    ollama.delete(name_model)
            print(f"{LOG_LEVEL[0]} Removed {len(removed_list)} models : {removed_list}")

        elif command[0] == 'lsvar':
            for name, value in globals().copy().items():
                if not name.startswith('__') or "--all" in command:
                    print(f"{name} = {value}\n")

        elif command[0] == 'clear':
            Cmd.clear()
            print(pyfiglet.figlet_format('DayDump', 'standard'))
            print(f"{LOG_LEVEL[2]} Type 'help' to see the list of available commands.")

        elif command[0] == 'reload':
            stop_event.set()
            subprocess.Popen(['python', 'DayDump.py'])
            exit()

        elif command[0] == 'exit':
            print(f"{LOG_LEVEL[2]} Exiting DayDump...")
            stop_event.set()
            exit()

        else:
            print(f"{command[0]} is not a valid command.")

if __name__ == "__main__":
    main()