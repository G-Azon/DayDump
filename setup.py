import subprocess
import sys
import webbrowser
from pathlib import Path

def create_venv_and_install_packages(directory: Path):
    subprocess.run([sys.executable, "-m", "venv", directory / "venv"])
    if sys.platform == 'linux':
        subprocess.run([directory / "venv/bin/pip", "install", "-r", "requirements.txt"])
    elif sys.platform == 'win32':
        subprocess.run([directory / "venv/Scripts/pip.exe", "install", "-r", "requirements.txt"])

def open_configuration_guide():
    url = "https://github.com/G-Azon/DayDump#configuration"
    webbrowser.open(url)

def main():
    if Path(__file__).parent == 'DayDump':
        daydump_dir = Path('.')
    elif Path('DayDump').exists():
        daydump_dir = Path('DayDump')
    else:
        subprocess.run(["git", "pull", "https://github.com/G-Azon/DayDump.git"])
        daydump_dir = Path('DayDump')

    print("Creating python virtual environement and installing packages...", end="\r")
    create_venv_and_install_packages(daydump_dir)
    print("Creating python virtual environement and installing packages... Done.")

    input("Press Enter to open the configuration guide...")
    open_configuration_guide()

if __name__ == "__main__":
    main()