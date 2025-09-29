from flask import Flask, render_template, request
import pandas as pd
import random

app = Flask(__name__)

# Load your Excel data
locations = pd.read_excel("locationinformation.xlsx")
weather = pd.read_excel("weather data.xlsx")

# Merge datasets on last_updated_epoch
data = pd.merge(locations, weather, on="last_updated_epoch")

@app.route("/", methods=["GET", "POST"])
def index():
    selected_city = None
    weather_info = None
    forecast = []

    cities = sorted(data["location_name"].unique())

    if request.method == "POST":
        selected_city = request.form.get("city")
        city_data = data[data["location_name"] == selected_city]

        if not city_data.empty:
            latest = city_data.iloc[-1]  # latest row for that city
            weather_info = {
                "temperature": latest["temperature_celsius"],
                "humidity": latest["humidity"],
                "wind": latest["wind_kph"],
                "direction": latest["wind_direction"]
            }

            # Generate 5-day forecast (mocked with random small variations)
            base_temp = latest["temperature_celsius"]
            for i in range(1, 6):
                forecast.append({
                    "day": f"Day {i}",
                    "temperature": round(base_temp + random.uniform(-2, 2), 1),
                    "humidity": random.randint(50, 80),
                    "wind": round(latest["wind_kph"] + random.uniform(-3, 3), 1)
                })

    return render_template("index.html", cities=cities,
                           selected_city=selected_city,
                           weather=weather_info,
                           forecast=forecast)

if __name__ == "__main__":
    app.run(debug=True)
