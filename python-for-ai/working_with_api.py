import requests
# Define the latitude and longitude for the location (e.g., Paris, France)



# Build the API URL
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&hourly=temperature_2m" 

# Make the API request
response = requests.get(url)
data = response.json()

print(data)

# Access specific data from the response (e.g., latitude)
data["latitude"] 

def get_weather(latitude, longitude):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&hourly=temperature_2m"
    data = requests.get(url).json()
    return data["latitude"], data["longitude"]

#Get weather for diifferent locations 
paris_weather = get_weather(48, 2.35)
nyc_weather = get_weather(40.71, -74.01)
tokyo_weather = get_weather(35.68, 139.76)
tamale_weather = get_weather(9.4034, 0.8424)

print(f"Paris Weather: {paris_weather}")
print(f"NYC Weather: {nyc_weather}")
print(f"Tokyo Weather: {tokyo_weather}")
print(f"Tamale Weather: {tamale_weather}")