
import requests

API_KEY = "YOUR_OPENWEATHER_API_KEY"

def get_weather(city):
    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()

        if response.status_code == 200:
            temperature = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            condition = data["weather"][0]["description"]
            city_name = data["name"]

            print("\n------ WEATHER REPORT ------")
            print("City:", city_name)
            print("Temperature:", temperature, "°C")
            print("Humidity:", humidity, "%")
            print("Weather:", condition)
            print("----------------------------")

        else:
            print("Error:", data.get("message", "Unable to fetch weather"))

    except requests.exceptions.RequestException:
        print("Network error. Please check your internet connection.")

def main():
    print("================================")
    print("       WEATHER APPLICATION")
    print("================================")

    while True:
        city = input("\nEnter city name (or exit): ")

        if city.lower() == "exit":
            print("Thank you for using Weather App!")
            break

        if city.strip():
            get_weather(city)
        else:
            print("Please enter a valid city name.")

if __name__ == "__main__":
    main()
