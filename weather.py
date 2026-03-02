import argparse
import os
import requests
import sys
from dotenv import load_dotenv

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

def main():
    parser = argparse.ArgumentParser(description="Get current weather for a city")
    parser.add_argument("city", type=str, help="Name of the city")
    parser.add_argument("-f", "--fahrenheit", action="store_true", help="Show temperature in Fahrenheit")
    
    args = parser.parse_args()
    api_key = os.getenv("API_KEY")

    if not api_key:
        print("Error: API_KEY not found in .env file.")
        sys.exit(1)

    get_weather(args.city, api_key, args.fahrenheit)
if __name__ == "__main__":
    main()