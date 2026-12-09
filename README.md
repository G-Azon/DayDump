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
<summary>Installation via setup</summary>

### You just have to download [setup.py](setup.py) and execute it with Python.
You still need to have the [Requirements](#requirements) installed on your computer.

</details>

<details>
<summary>Manual Installation</summary>

### Clone the repository

```bash
git clone https://github.com/G-Azon/DayDump.git
cd DayDump
```

### Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

</details>

## Configuration

Create a `.env` file in the project root directory.

Configure the following environment variables:

| Variable | Description |
|---|---|
| `NTFY_CHANNEL` | ntfy notification channel |
| `NTFY_TOKEN` | ntfy authentication token (optional when using a channel without authentication) |
| `USERNAME` | User name |
| `USER_CITY` | User's city |
| `USER_COUNTRYCODE` | User's country code |

**Important:** Never share your `.env` file or commit it to Git.

## Usage

```bash
venv/bin/python main.py
```

Once you are in the console type `help`.

## Python compatibility

DayDump is developed with **Python 3.13**

Python 3.10 is the theoretical minimum version based on the project's dependencies. Compatibility with older versions has not been tested.

## License

This project is licensed under the [MIT License](LICENSE).