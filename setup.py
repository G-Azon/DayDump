import subprocess
import sys

subprocess.run([sys.executable, "-m", "venv", "venv"])

if sys.platform == 'linux':
    subprocess.run(["venv/bin/pip", "install", "-r", "requirements.txt"])

elif sys.platform == 'win32':
    subprocess.run(["venv/Scripts/pip.exe", "install", "-r", "requirements.txt"])