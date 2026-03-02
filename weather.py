import argparse
from datetime import datetime
import os
import requests
import sys
from dotenv import load_dotenv
from datetime import datetime
from colorama import Fore, Style, init
import pyfiglet

# Initialize Colorama (required for Windows compatibility)
init()

# Load the environment variables from .env file
load_dotenv()

def get_weather(city, api_key, fahrenheit=False):
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    unit_system = 'imperial' if fahrenheit else 'metric'
    unit_symbol = "°F" if fahrenheit else "°C"

    params = {
        'q': city,
        'appid': api_key,
        'units': unit_system
    }

    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()
        data = response.json()
        
        city_name = data['name']
        temp = data['main']['temp']
        description = data['weather'][0]['description']
        wind_speed = data['wind']['speed']

        # 1. ASCII Art Title
        title = pyfiglet.figlet_format(city_name, font="slant")
        print(Fore.CYAN + title + Style.RESET_ALL)

        # 2. Color Logic for Temperature
        if temp > 30 if not fahrenheit else temp > 86:
            temp_color = Fore.RED  # Hot
        elif temp < 10 if not fahrenheit else temp < 50:
            temp_color = Fore.BLUE # Cold
        else:
            temp_color = Fore.GREEN # Pleasant

        # 3. Print with Colors
        print(f"Temperature: {temp_color}{temp}{unit_symbol}{Style.RESET_ALL}")
        print(f"Condition:   {Fore.YELLOW}{description.capitalize()}{Style.RESET_ALL}")
        print(f"Wind Speed:  {wind_speed} m/s")
        print("----------------------------\n")

    except requests.exceptions.HTTPError as err:
        if response.status_code == 404:
            print(f"Error: City '{city}' not found.")
        elif response.status_code == 401:
            print("Error: Invalid API Key.")
        else:
            print(f"HTTP Error: {err}")
    except Exception as e:
        print(f"An error occurred: {e}")

def get_forecast(city, api_key, fahrenheit=False):
    base_url = "http://api.openweathermap.org/data/2.5/forecast"
    unit_system = 'imperial' if fahrenheit else 'metric'
    unit_symbol = "°F" if fahrenheit else "°C"

    params = {
        'q': city,
        'appid': api_key,
        'units': unit_system
    }

    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()
        data = response.json()

        print(f"\n{Fore.CYAN}--- 5-Day Forecast for {data['city']['name']} ---{Style.RESET_ALL}")
        
        forecast_list = data['list'][::8] 

        for day in forecast_list:
            date = datetime.fromtimestamp(day['dt']).strftime('%A, %b %d')
            temp = day['main']['temp']
            desc = day['weather'][0]['description'].capitalize()
            
            # Simple coloring for forecast temps
            color = Fore.GREEN
            if temp > 25: color = Fore.RED
            if temp < 10: color = Fore.BLUE

            print(f"{date}: {color}{temp}{unit_symbol}{Style.RESET_ALL} - {desc}")
        
        print("-------------------------------------------\n")

    except requests.exceptions.HTTPError as err:
        print(f"HTTP Error: {err}")
    except Exception as e:
        print(f"An error occurred: {e}")
             
def main():
    parser = argparse.ArgumentParser(description="Get current weather for a city")
    parser.add_argument("city", type=str, help="Name of the city")
    parser.add_argument("-f", "--fahrenheit", action="store_true", help="Show temperature in Fahrenheit")
    parser.add_argument("--forecast", action="store_true", help="Show 5-day forecast")

    args = parser.parse_args()
    api_key = os.getenv("API_KEY")

    if not api_key:
        print("Error: API_KEY not found in .env file.")
        sys.exit(1)

    if args.forecast:
        get_forecast(args.city, api_key, args.fahrenheit)
    else:
        get_weather(args.city, api_key, args.fahrenheit)
if __name__ == "__main__":
    main()