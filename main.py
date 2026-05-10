import requests
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create folders
os.makedirs("outputs", exist_ok=True)
os.makedirs("images", exist_ok=True)
os.makedirs("reports", exist_ok=True)

print("\n===== WEATHER FORECAST & ALERT APPLICATION =====\n")

# City input
city = input("Enter City Name: ")

# Open-Meteo API (No API key needed)
url = f"https://wttr.in/{city}?format=j1"

try:
    response = requests.get(url)

    data = response.json()

    current = data['current_condition'][0]

    temp = current['temp_C']
    humidity = current['humidity']
    weather_desc = current['weatherDesc'][0]['value']
    wind_speed = current['windspeedKmph']

    print("\nCURRENT WEATHER:\n")

    print("City:", city)
    print("Temperature:", temp, "°C")
    print("Humidity:", humidity, "%")
    print("Weather:", weather_desc)
    print("Wind Speed:", wind_speed, "km/h")

    alerts = []

    # Alert Logic
    if int(temp) >= 35:
        alerts.append("⚠️ High Temperature Alert!")

    if int(humidity) >= 80:
        alerts.append("⚠️ High Humidity Alert!")

    if int(wind_speed) >= 40:
        alerts.append("⚠️ High Wind Alert!")

    if "rain" in weather_desc.lower():
        alerts.append("⚠️ Rain Alert!")

    print("\nALERTS:\n")

    if alerts:
        for alert in alerts:
            print(alert)
    else:
        print("No Weather Alerts")

    # Save report
    report_data = {
        "City": [city],
        "Temperature": [temp],
        "Humidity": [humidity],
        "Weather": [weather_desc],
        "Wind Speed": [wind_speed]
    }

    df = pd.DataFrame(report_data)

    df.to_csv("outputs/weather_report.csv", index=False)

    # Visualization
    sns.set_style("darkgrid")

    plt.figure(figsize=(8,5))

    plt.bar(
        ["Temperature", "Humidity", "Wind Speed"],
        [int(temp), int(humidity), int(wind_speed)]
    )

    plt.title(f"Weather Analysis - {city}")

    plt.tight_layout()

    plt.savefig("images/weather_chart.png")

    # Text report
    with open("reports/final_report.txt", "w") as f:

        f.write("===== WEATHER REPORT =====\n\n")

        f.write(f"City: {city}\n")

        f.write(f"Temperature: {temp} °C\n")

        f.write(f"Humidity: {humidity} %\n")

        f.write(f"Weather: {weather_desc}\n")

        f.write(f"Wind Speed: {wind_speed} km/h\n\n")

        f.write("ALERTS:\n")

        if alerts:
            for alert in alerts:
                f.write(alert + "\n")
        else:
            f.write("No Weather Alerts")

    print("\nWeather Report Generated!")

    print("\nVisualization Saved!")

    print("\nPROJECT COMPLETED 🚀")

except Exception as e:

    print("\nError:", e)