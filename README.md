<div>

[![Buy Me A Coffee](https://img.shields.io/badge/Buy%20me%20a%20coffee-FFDD00?style=for-the-badge&logo=buy-me-a-coffee&logoColor=black)](https://buymeacoffee.com/g_azon)

</div>

# DayDump

**Your personal daily assistant.**

DayDump is a Python-based assistant designed to provide useful daily updates.

Built with Python, it uses weather data from Open-Meteo and notification services to deliver relevant information directly to users.

## Features

- 🌤️ Weather information powered by Open-Meteo.
- 🔔 Push notifications through ntfy.
- ⏰ Scheduled daily weather updates.
- ⚙️ Environment-based configuration.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Open-Meteo | Weather data provider |
| ntfy | Push notifications |

## Installation

### Requirements

- **[Python](https://www.python.org/) [>= 3.10](#python-compatibility)**
- **Internet connection**
- **[Git](https://git-scm.com/)**
- **[Ollama](https://ollama.com/)**
- **[A subscribed ntfy channel](https://docs.ntfy.sh/subscribe/phone/)**

<details open>
<summary>Installation via setup.py</summary>

<big>**You just have to download [setup.py](setup.py) and execute it with Python.**</big>

You still need to have the [Requirements](#requirements) installed on your computer.

</details>

<details>
<summary>Manual Installation</summary>

### Clone the repository

```bash
git clone https://github.com/G-Azon/DayDump.git
cd DayDump
```

or you can download the repo manually with [this link](https://github.com/G-Azon/DayDump/archive/refs/heads/main.zip) and extract it.

### Create a virtual environment

```bash
python3 -m venv venv
```

### Install dependencies

**Linux** & **macOS**:
```bash
venv/bin/pip install -r requirements.txt
```
**Windows**:
```batch
venv/Scripts/pip.exe install -r requirements.txt
```

</details>

## Configuration

`setup.py` should automatically create a dummy `.env` file in the project's root directory. If it doesn't

<details open>
<summary>If it does</summary>

Configure the following environment variables:

| Variable | Description |
|---|---|
| `NTFY_CHANNEL` | ntfy topic to subscribe to |
| `NTFY_TOKEN` | ntfy authentication token (optional when using a channel without authentication) |
| `USERNAME` | Your name |
| `USER_CITY` | Your city |
| `USER_COUNTRYCODE` | Your country code (example : US, FR, ES, GB, DE) |

</details>

<details>
<summary>If it doesn't</summary>

Create and `.env` file in the project's root directory and add the following variables:

| Variable | Description |
|---|---|
| `NTFY_CHANNEL` | ntfy topic to subscribe to |
| `NTFY_TOKEN` | ntfy authentication token (optional when using a channel without authentication) |
| `USERNAME` | Your name |
| `USER_CITY` | Your city |
| `USER_COUNTRYCODE` | Your country code (example : US, FR, ES, GB, DE) |

</details>

**Important:** Never share your `.env` file or commit it to Git.

## Usage

<details open>
<summary>Start via start.py</summary>

<big>**You just have to run [start.py](start.py) with Python.**</big>

Make sure you've completed the [installation](#installation) section.

</details>

<details>
<summary>Start manually</summary>

Run the following commands in the project's root directory.

**Linux** & **macOS**:
```bash
venv/bin/python main.py
```
**Windows**:
```batch
venv/Scripts/python.exe main.py
```

Once you are in the console type `help`.

</details>

## Python compatibility

DayDump is developed with **Python 3.13**

Python 3.10 is the theoretical minimum version based on the project's dependencies. Compatibility with older versions has not been tested.

## AI usage

DayDump was developed entirely by me. I used AI to help me learn how to code, so my code may not be perfect and might look AI-generated.

AI also helped me write the README and some other text in English.

## License

This project is licensed under the [MIT License](LICENSE).

<div align="center">

[![Discord](https://cdn.prod.website-files.com/6257adef93867e50d84d30e2/66e3d74e9607e61eeec9c91b_Logo.svg)](https://discord.gg/fAQJYVZRjw) | [![Buy Me A Coffee](https://img.shields.io/badge/Buy%20me%20a%20coffee-FFDD00?style=for-the-badge&logo=buy-me-a-coffee&logoColor=black)](https://buymeacoffee.com/g_azon)

</div>