import requests

API_KEY = "e9e4024558dca5be10e32db0ed263aab"

def get_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url, timeout=5)
        data = response.json()

        # Check API response
        if response.status_code != 200:
            print(f"❌ Error: {data.get('message', 'Something went wrong')}")
            return

        # Extract data
        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]
        weather = data["weather"][0]["description"].title()
        wind = data["wind"]["speed"]
        country = data["sys"]["country"]

        # Display nicely
        print("\n🌦️ Weather Report")
        print("-" * 30)
        print(f"📍 Location     : {city.title()}, {country}")
        print(f"🌡️ Temperature : {temp}°C")
        print(f"🤒 Feels Like  : {feels_like}°C")
        print(f"💧 Humidity    : {humidity}%")
        print(f"🔵 Pressure    : {pressure} hPa")
        print(f"🌬️ Wind Speed  : {wind} m/s")
        print(f"☁️ Condition   : {weather}")
        print("-" * 30)

    except requests.exceptions.RequestException:
        print("❌ Network error! Check your internet connection.")

def main():
    print("🌍 Welcome to Weather App")

    while True:
        city = input("\nEnter city name (or 'exit' to quit): ").strip()

        if city.lower() == "exit":
            print("👋 Goodbye!")
            break

        if city == "":
            print("⚠️ City name cannot be empty!")
            continue

        get_weather(city)

if __name__ == "__main__":
    main()