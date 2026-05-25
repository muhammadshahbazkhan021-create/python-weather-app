
import os
import requests
from dotenv import load_dotenv
load_dotenv()
#                Configuration 
API_KEY = os.getenv("API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

#                Core functions 

def get_weather(city: str, units: str = "metric") -> dict:
    params = {
        "q":      city,
        "appid":  API_KEY,
        "units":  units,
    }
    response = requests.get(BASE_URL, params=params, timeout=10)
    response.raise_for_status()          
    return response.json()


def display_weather(data: dict, units: str = "metric") -> None:
    """Pretty-print weather info extracted from the API response dict."""
    temp_unit = "°C" if units == "metric" else ("°F" if units == "imperial" else "K")
    speed_unit = "mph" if units == "imperial" else "m/s"

    city      = data["name"]
    country   = data["sys"]["country"]
    temp      = data["main"]["temp"]
    feels     = data["main"]["feels_like"]
    humidity  = data["main"]["humidity"]
    pressure  = data["main"]["pressure"]
    desc      = data["weather"][0]["description"].title()
    wind_spd  = data["wind"]["speed"]
    wind_dir  = data["wind"].get("deg", "N/A")
    visibility = data.get("visibility", "N/A")
    if isinstance(visibility, int):
        visibility = f"{visibility / 1000:.1f} km"

    print("\n" + "─" * 40)
    print(f"    {city}, {country}")
    print("─" * 40)
    print(f"     Temperature  : {temp}{temp_unit}  (feels like {feels}{temp_unit})")
    print(f"     Conditions   : {desc}")
    print(f"     Humidity      : {humidity}%")
    print(f"     Pressure      : {pressure} hPa")
    print(f"     Wind          : {wind_spd} {speed_unit}  at {wind_dir}°")
    print(f"     Visibility    : {visibility}")
    print("─" * 40 + "\n")


# ── Entry point ────────────────────────────────────────────────────────────────

def main() -> None:
    print("=" * 40)
    print("        Python Weather App")
    print("=" * 40)

    # Unit preference
    print("\nTemperature units:")
    print("  1. Metric   (°C / m/s)")
    print("  2. Imperial (°F / mph)")
    choice = input("Choose [1/2, default 1]: ").strip()
    units = "imperial" if choice == "2" else "metric"

    while True:
        city = input("\nEnter city name (or 'quit' to exit): ").strip()

        if city.lower() in ("quit", "q", "exit"):
            print("Goodbye Users and thanks for using my app! ")
            break

        if not city:
            print("Please enter a city name.")
            continue

        try:
            data = get_weather(city, units)
            display_weather(data, units)

        except requests.exceptions.HTTPError as e:
            status = e.response.status_code
            if status == 401:
                print("  Invalid API key. Check your key at openweathermap.org.")
            elif status == 404:
                print(f"  City '{city}' not found. Try 'City,CountryCode', e.g. 'Karachi,PK'.")
            else:
                print(f"  HTTP error {status}: {e}")

        except requests.exceptions.ConnectionError:
            print("  No internet connection. Please check your network.")

        except requests.exceptions.Timeout:
            print("  Request timed out. Try again later.")

        except KeyError as e:
            print(f"  Unexpected response format — missing key: {e}")


if __name__ == "__main__":
    main()