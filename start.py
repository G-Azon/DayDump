import subprocess
import sys

if sys.platform == 'linux' or sys.platform == 'darwin':
    subprocess.run(["venv/bin/python", "main.py"], check=True)
elif sys.platform == 'win32':
    subprocess.run(["venv/Scripts/python.exe", "main.py"], check=True)
else:
    print("The launcher doesn't work with your system.")
    input("Press enter to close the setup...")
    exit()