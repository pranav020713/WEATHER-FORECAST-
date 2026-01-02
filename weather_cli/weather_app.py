import requests
api_key = "3222a30c5b8cde687dbeeed4c7ce923e"   
base_url = "http://api.openweathermap.org/data/2.5/weather"
print("Weather App")
city = input("Enter city name: ")

final_url = base_url + "?q=" + city + "&appid=" + api_key + "&units=metric"

response = requests.get(final_url)
data = response.json()
if data.get("cod") == 200:
    main_info = data["main"]
    weather_list = data["weather"]
    wind_info = data["wind"]

    temperature = main_info["temp"]
    humidity = main_info["humidity"]
    description = weather_list[0]["description"]
    wind_speed = wind_info["speed"]

    print("\nWeather for:", city)
    print("Temperature:", temperature, "°C")
    print("Humidity   :", humidity, "%")
    print("Wind Speed :", wind_speed, "m/s")
    print("Condition  :", description)
else:
    print("Sorry, city not found. Please check the spelling.")
