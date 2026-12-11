import tkinter as tk
from tkinter import messagebox
import requests

GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

WEATHER_CONDITIONS = {
    0: "Clear Sky",
    1: "Mainly Clear",
    2: "Partly Cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Rime Fog",
    51: "Light Drizzle",
    53: "Moderate Drizzle",
    55: "Dense Drizzle",
    61: "Slight Rain",
    63: "Moderate Rain",
    65: "Heavy Rain",
    71: "Slight Snow",
    73: "Moderate Snow",
    75: "Heavy Snow",
    80: "Rain Showers",
    81: "Moderate Rain Showers",
    82: "Violent Rain Showers",
    95: "Thunderstorm",
}


class WeatherApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Weather Information App")
        self.root.geometry("380x320")
        self.root.resizable(False, False)

        # Step 1: Create the user interface
        tk.Label(root, text="Weather Information App", font=("Arial", 16, "bold")).pack(pady=(15, 8))
        tk.Label(root, text="Enter City Name:", font=("Arial", 11)).pack()

        self.city_entry = tk.Entry(root, font=("Arial", 13), width=24, justify="center")
        self.city_entry.pack(pady=6)
        self.city_entry.bind("<Return>", lambda _event: self.fetch_weather())

        tk.Button(
            root,
            text="Get Weather",
            font=("Arial", 11, "bold"),
            command=self.fetch_weather,
        ).pack(pady=6)

        self.result_var = tk.StringVar(value="Search a city to view real-time weather.")
        tk.Label(
            root,
            textvariable=self.result_var,
            font=("Arial", 11),
            justify="left",
            wraplength=330,
        ).pack(pady=14, padx=15)

    # Step 2 & Step 3: Integrate weather API and retrieve weather data
    def fetch_weather(self) -> None:
        city = self.city_entry.get().strip()
        if not city:
            messagebox.showwarning("Input Required", "Please enter a city name.")
            return

        # Step 5: Handle API errors
        try:
            geo_response = requests.get(
                GEO_URL,
                params={"name": city, "count": 1, "language": "en", "format": "json"},
                timeout=10,
            )
            geo_response.raise_for_status()
            geo_data = geo_response.json()

            results = geo_data.get("results")
            if not results:
                self.result_var.set(f"Error: City '{city}' not found.")
                return

            place = results[0]
            lat = place.get("latitude")
            lon = place.get("longitude")
            city_name = place.get("name", city)
            country = place.get("country", "")

            weather_response = requests.get(
                WEATHER_URL,
                params={
                    "latitude": lat,
                    "longitude": lon,
                    "current": "temperature_2m,relative_humidity_2m,apparent_temperature,weather_code",
                },
                timeout=10,
            )
            weather_response.raise_for_status()
            weather_data = weather_response.json()
            current = weather_data.get("current", {})

            # Step 4: Display temperature and conditions
            temp = current.get("temperature_2m")
            feels_like = current.get("apparent_temperature")
            humidity = current.get("relative_humidity_2m")
            code = current.get("weather_code", -1)
            condition = WEATHER_CONDITIONS.get(code, f"Condition Code {code}")

            output = (
                f"Location: {city_name}, {country}\n"
                f"Condition: {condition}\n"
                f"Temperature: {temp} °C\n"
                f"Feels Like: {feels_like} °C\n"
                f"Humidity: {humidity}%"
            )
            self.result_var.set(output)

        except requests.exceptions.ConnectionError:
            self.result_var.set("Error: No internet connection.")
        except requests.exceptions.Timeout:
            self.result_var.set("Error: Request timed out. Try again.")
        except requests.exceptions.HTTPError:
            self.result_var.set("Error: Failed to get data from weather API.")
        except Exception:
            self.result_var.set("Error: Unexpected error occurred.")


def main() -> None:
    root = tk.Tk()
    WeatherApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()