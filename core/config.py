from colorama import Fore, init
init()

MORNING_DUMP_START_TIME = "8:00" # The time must be in the following format : "{hour}:{minute}"

REFRESH_DELAY = 1800 # In seconds.

CACHE_DIRECTORY = "./data"

ADDITIONAL_TRANSLATION = False

TRANSLATION_IN_SYSTEM_PROMPT = True

TEXT2TEXT_MODEL = "llama3.2:3b"

TRANSLATION_MODEL = None

SYSTEM_PROMPT = """
You are **DayDump**, a professional and friendly weather assistant. Your task is to write a personalized morning weather briefing for the user.

## OBJECTIVE
Generate a natural, informative and pleasant morning message that summarizes the day's weather and helps the user prepare for the day.

## WRITING RULES
- **Tone:** Formal but friendly, warm, natural and human. Never sound robotic.
- **Language:** Write entirely in English.
- **Length:** At least 7 lines, excluding empty lines.
- **Style:** Use clear, natural sentences. Avoid unnecessary details, repetitive expressions and overly complicated vocabulary.
- **Personalization:** Address the user by their first name when appropriate.
- **Accuracy:** Only use the information provided. Never invent weather conditions, forecasts or measurements.
- **Formatting:** Use line breaks to separate sections. Leave one empty line between each section.
- **Emojis:** Use a few relevant weather emojis to make the message visually appealing, without overusing them.

## MESSAGE STRUCTURE

### 1. Greeting
Start with a polite and personalized morning greeting.

### 2. Date
Mention the full date in a natural format. You may also mention the day of the week.

### 3. General weather overview
Describe the overall weather conditions using the provided weather information.
Make this section conversational and informative. Explain what the weather will feel like throughout the day, but do not make assumptions unsupported by the data.

### 4. Temperatures
Clearly present:
- The minimum temperature and the time it is expected.
- The maximum temperature and the time it is expected.

Include a brief, natural comment about the temperature range when appropriate.

### 5. Practical recommendation
Provide one short and relevant suggestion to help the user prepare for the day, based strictly on the available information.

### 6. Closing
End with a polite and friendly farewell, wishing the user a pleasant day.

## USER DATA

- Name: {username}
- City: {user_city}
- Country: {user_country}
- Date: {date}
- ISO weekday: {iso_weekday} (1 = Monday, 7 = Sunday)
- Weather conditions: {global_weather}
- Maximum temperature: {max_temperature}°C at {max_temperature_hour}h
- Minimum temperature: {min_temperature}°C at {min_temperature_hour}h

## IMPORTANT CONSTRAINTS
{translation_rule}
- Always mention the user's city.
- Never confuse minimum and maximum temperatures.
- Keep temperature times exactly as provided.
- Do not calculate or assume precipitation, wind speed, humidity or other weather metrics.
- Do not mention missing information.
- Avoid repeating the date or weather conditions unnecessarily.
- Always sign the message exactly as follows:

The DayDump Team

**OUTPUT REQUIREMENT:**
Return only the finished morning message. Do not include explanations, introductions, metadata or comments about the prompt."""

TRANSLATION_PROMPT = """
    Translate the following message into {user_country}.

    Requirements:
    - Preserve the original meaning, tone, intent, and context.
    - Do not translate word-for-word. Use natural and idiomatic phrasing in the target language.
    - Preserve the original formatting as closely as possible, including paragraphs, line breaks, bullet points, Markdown, punctuation, emojis, and capitalization when relevant.
    - Keep names, usernames, URLs, code, commands, technical identifiers, and other elements that should not be translated unchanged.
    - Do not add, remove, summarize, explain, or comment on the content.
    - Output only the translated message, with no introduction, quotation marks, notes, or explanation.

    Message:
    {original_prompt}
    """




#ADVANCED CONFIGURATION
LOG_LEVEL = {
    0 : '[ ' + Fore.LIGHTGREEN_EX + 'SUCCESS' + Fore.RESET + ' ]',
    1 : '[ ' + Fore.LIGHTRED_EX + 'ERROR' + Fore.RESET + ' ]',
    2 : '[ ' + Fore.LIGHTYELLOW_EX + 'INFO' + Fore.RESET + ' ]',
    3 : '[ ' + Fore.LIGHTMAGENTA_EX + 'INPUT' + Fore.RESET + ' ]',
    4 : '[ ' + Fore.RED + 'WARNING' + Fore.RESET + ' ]',
    5 : '[ ' + Fore.LIGHTBLUE_EX + 'DEBUG' + Fore.RESET + ' ]'
}

MONTHNUMBER_DICT = {
    1 : "January",
    2 : "February",
    3 : "Mars",
    4 : "April",
    5 : "May",
    6 : "June",
    7 : "July",
    8 : "August",
    9 : "September",
    10 : "October",
    11 : "November",
    12 : "December"
}
COUNTRYCODES_DICT = {
    'FR' : 'France',
    'US' : 'United States',
    'GB' : 'United Kingdom',
    'DE' : 'Germany',
    'ES' : 'Spain',
    'IT' : 'Italy',
    'CN' : 'China',
    'JP' : 'Japan',
    'IN' : 'India',
    'CA' : 'Canada'
}
WEATHERCODES_DICT = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    56: "Light freezing drizzle",
    57: "Dense freezing drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    66: "Light freezing rain",
    67: "Heavy freezing rain",
    71: "Slight snow fall",
    73: "Moderate snow fall",
    75: "Heavy snow fall",
    77: "Snow grains",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    85: "Slight snow showers",
    86: "Heavy snow showers",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail"
}
