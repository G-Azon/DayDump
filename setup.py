import subprocess
import sys
import webbrowser
from pathlib import Path
import os

import requests

def create_venv_and_install_packages(main_dir: Path):
    subprocess.run([sys.executable, "-m", "venv", main_dir / "venv"])
    if sys.platform == 'linux' or sys.platform == 'darwin':
        subprocess.run([main_dir / "venv/bin/pip", "install", "-r", main_dir / "requirements.txt"], check=True)
    elif sys.platform == 'win32':
        subprocess.run([main_dir / "venv/Scripts/pip.exe", "install", "-r", main_dir / "requirements.txt"], check=True)
    else:
        print("The setup doesn't work with your system.")
        input("Press enter to close the setup...")
        exit()

def open_configuration_guide():
    url = "https://github.com/G-Azon/DayDump#configuration"
    webbrowser.open(url)

def create_dummy_env(main_dir: Path):
    dummy_env_content = """
NTFY_CHANNEL = https://ntfy.sh/DayDump
NTFY_TOKEN = 
USERNAME = John Doe
USER_CITY = New York
USER_COUNTRYCODE = US
"""
    with open(main_dir / ".env", "w") as file:
        file.write(dummy_env_content)

def update():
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
            print(f"Your version is {i} commits behind. We are updating it...")
            subprocess.run(['git', 'pull', 'origin', 'main'])
        except IndexError:
            print(f"We couldn't determine whether your version is up to date.")

    if actual_version_sha == github_commit_log[0]['sha']:
        print("Your DayDump version is up to date.")

def main():
    if sys.version_info < (3, 10):
        print("Python 3.10 or higher is required.")
        exit()

    if Path(__file__).parent.name == 'DayDump':
        daydump_dir = Path('.')
        update()
    elif Path('DayDump').exists():
        daydump_dir = Path('DayDump')
    else:
        subprocess.run(["git", "clone", "https://github.com/G-Azon/DayDump.git"])
        daydump_dir = Path('DayDump')

    print("Creating python virtual environement and installing packages...")
    create_venv_and_install_packages(daydump_dir)
    print("Creating python virtual environement and installing packages... Done.")

    print("Creating a dummy .env file...")
    create_dummy_env(daydump_dir) if not Path(daydump_dir / ".env").exists() else None
    print("Creating a dummy .env file... Done.")

    if input("Open the configuration guide [y/n] ? ").lower() == "y":
        open_configuration_guide()

    input("Press enter to close the setup...")
    exit()

if __name__ == "__main__":
    main()