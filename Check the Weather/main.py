import requests


# Using OpenWeather APT: "https://openweathermap.org/api" 

def get_weather_data(city_name):

    API_KEY = "b8c6e3cc48aed6d5d6ab81d548fc7f07"  # Replace with your own API key if needed
    URL = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_KEY}"
    
    try:
        response = requests.get(URL)
        data = response.json()
        
        if data["cod"] != 200:
            print(" City not found or API error!")
            return
        
        weather = data["weather"][0]
        main = data["main"]

        print(f"\nWeather in {city_name}:")
        print("-"*35)
        print()
        print(f"- Condition: {weather['main']} ({weather['description']})")
        print(f"- Temperature: {main['temp'] - 273.15:.2f}°C")  # Kelvin to Celsius
        print(f"- Feels Like: {main['feels_like'] - 273.15:.2f}°C")
        print(f"- Pressure: {main['pressure']} hPa")
        print(f"- Humidity: {main['humidity']}%")
        print()
        
    except Exception as e:
        print("Error fetching weather data:", e)

if __name__ == '__main__':
    print("- "*8, "Check The Weather","- "*8)
    print()
    city_name = input("Enter City Name: ").strip()
    get_weather_data(city_name)


