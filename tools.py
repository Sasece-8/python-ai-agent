from datetime import datetime
import requests
from Utilities.utilities import log
import json


def get_current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_city_weather(city):
    url = f"https://wttr.in/{city}?format=3"
    response = requests.get(url, timeout=10)
    response.raise_for_status()  # Raise an error for bad responses
    return response.text

def get_user_city():
    return "Bangalore"

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "Get the current date and time in the format YYYY-MM-DD HH:MM:SS",
            "parameters": {"type": "object", "properties": {}}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_city_weather",
            "description": "Get the current weather for a specified city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "The name of the city to get the weather for."
                    }
                },
                "required": ["city"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_user_city",
            "description": "Returns the city where user lives. Use this when user says 'my city' or 'my location' or 'where I Live', without naming the city.",
            "parameters": {"type": "object", "properties": {}}
        }
    }
]

FUNC_NAME_TO_FUNC = {
    "get_current_time": get_current_time,
    "get_city_weather": get_city_weather,
    "get_user_city": get_user_city
}

def run_tool(tool_call):
    func_name = tool_call.function.name
    func_args = {}
    try:
        func_args = json.loads(tool_call.function.arguments or "{}")
        function = FUNC_NAME_TO_FUNC[func_name]
        log(f" {func_name}({func_args})")
        result = function(**func_args)
    except Exception as e:
        result = f"Error calling function {func_name}: {e}"

    log(f" {func_name} returned: {result}")
    return str(result)