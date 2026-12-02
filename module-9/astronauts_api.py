
# Name: Robert Cuevas
# Date: December 2, 2026
# Assignment: Module 9 - APIs
# Purpose: Retrieve and display astronaut data
# using the Open Notify API.

import requests
import json


# Function to format JSON data.
def jprint(obj):
    text = json.dumps(obj, sort_keys=True, indent=4)
    print(text)


# Send a GET request to the astronaut API.
response = requests.get(
    "http://api.open-notify.org/astros.json",
    timeout=15
)

# Display the HTTP status code.
print("Status Code:", response.status_code)

# Check whether the request was successful.
response.raise_for_status()

# Convert the API response into Python data.
astronaut_data = response.json()

# Display the formatted JSON response.
print("\n-- FORMATTED JSON RESPONSE --")
jprint(astronaut_data)

# Display the number of astronauts.
print("\nNumber of astronauts:", astronaut_data["number"])

# Display each astronaut and their spacecraft.
print("\n-- ASTRONAUTS IN SPACE --")

for person in astronaut_data["people"]:
    print(f"Name: {person['name']}")
    print(f"Spacecraft: {person['craft']}")
    print()
