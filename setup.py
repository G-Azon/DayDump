import subprocess
import sys
import webbrowser
from pathlib import Path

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

def main():
    if sys.version_info < (3, 10):
        print("Python 3.10 or higher is required.")
        exit()

    if Path(__file__).parent.name == 'DayDump':
        daydump_dir = Path('.')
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