import argparse
from datetime import datetime
import os
import requests
import sys
from dotenv import load_dotenv
from datetime import datetime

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

        print(f"\n--- Weather in {city_name} ---")
        print(f"Temperature: {temp}{unit_symbol}")
        print(f"Condition:   {description.capitalize()}")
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

        print(f"\n--- 5-Day Forecast for {data['city']['name']} ---")
        
        # The API returns data every 3 hours (8 readings per day).
        # We take every 8th reading to get one per day.
        # We take entries at index 0, 8, 16, 24, 32.
        forecast_list = data['list'][::8] 

        for day in forecast_list:
            # Convert timestamp to readable date
            date = datetime.fromtimestamp(day['dt']).strftime('%A, %b %d')
            temp = day['main']['temp']
            desc = day['weather'][0]['description'].capitalize()
            
            print(f"{date}: {temp}{unit_symbol} - {desc}")
        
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