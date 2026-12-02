
# Name: Robert Cuevas
# Date: December 2, 2026
# Assignment: Module 9 - APIs
# Purpose: Retrieve and display weather data
# for Orlando, Florida using the Open-Meteo API.

import requests
import json


# Function to format JSON data.
def jprint(obj):
    text = json.dumps(obj, sort_keys=True, indent=4)
    print(text)


# Define the weather API URL.
url = "https://api.open-meteo.com/v1/forecast"

# Define the location and weather parameters.
parameters = {
    "latitude": 28.5383,
    "longitude": -81.3792,
    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
    "temperature_unit": "fahrenheit",
    "wind_speed_unit": "mph",
    "timezone": "America/New_York"
}

# Send a GET request to the weather API.
response = requests.get(
    url,
    params=parameters,
    timeout=15
)

# Display the connection status.
print("Status Code:", response.status_code)

# Verify that the request was successful.
response.raise_for_status()

# Display the unformatted JSON response.
print("\n-- UNFORMATTED JSON RESPONSE --")
print(response.text)

# Display the formatted JSON response.
print("\n-- FORMATTED JSON RESPONSE --")
jprint(response.json())
