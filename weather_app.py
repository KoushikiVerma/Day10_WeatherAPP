# Task 10
# Weather App using API

import requests

API_KEY = "ff51b7c67903469c050b3dd461f510e0"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

print("Welcome to the Weather App")
city = input("Enter city name: ").strip()

# Create URL with parameters
params = {
    "q": city,
    "appid": API_KEY,
    "units": "metric"
}

# Fetch data from OpenWeatherMap
response = requests.get(BASE_URL, params=params)

# Debug info (optional)
print("Status Code:", response.status_code)

# Check for successful response
if response.status_code == 200:
    data = response.json()
    weather = data['weather'][0]['description']
    temp = data['main']['temp']
    feels_like = data['main']['feels_like']
    humidity = data['main']['humidity']
    wind_speed = data['wind']['speed']

    print(f"\nCity: {city.title()}")
    print(f"Temperature: {temp}°C")
    print(f"Feels like: {feels_like}°C")
    print(f"Humidity: {humidity}%")
    print(f"Wind Speed: {wind_speed} m/s")
    print(f"Weather: {weather.capitalize()}")
else:
    print("\nError fetching data. Please check the city name or API key.")
