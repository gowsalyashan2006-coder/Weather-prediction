import requests

# Enter your OpenWeatherMap API key here
API_KEY = "0d6a84e1db574c147360c35f448bc808"

# Get city name from user
city = input("Enter city name: ")

# API URL
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

# Send request
response = requests.get(url)
data = response.json()

# Display weather information
if data["cod"] == 200:
    print("\nWeather Details")
    print("----------------")
    print("City:", data["name"])
    print("Country:", data["sys"]["country"])
    print("Temperature:", data["main"]["temp"], "°C")
    print("Feels Like:", data["main"]["feels_like"], "°C")
    print("Humidity:", data["main"]["humidity"], "%")
    print("Weather:", data["weather"][0]["main"])
    print("Description:", data["weather"][0]["description"])
    print("Wind Speed:", data["wind"]["speed"], "m/s")
else:
    print("Error:", data["message"])
