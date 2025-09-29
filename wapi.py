from flask import Flask, render_template, request
import requests
from datetime import datetime

app = Flask(__name__)

API_KEY = "9886fb46f078a318bbb8f1edf2230fd6"   # Replace with your OpenWeather key
BASE_URL = "https://api.openweathermap.org/data/2.5"

CITIES = ["Hyderabad", "Mumbai", "Delhi", "Chennai", "Bengaluru", "Kolkata", "London", "New York", "Tokyo"]

@app.route("/", methods=["GET", "POST"])
def index():
    weather_data, forecast_data, selected_city = None, None, None

    if request.method == "POST":
        selected_city = request.form.get("city")

        if selected_city:
            current_url = f"{BASE_URL}/weather?q={selected_city}&appid={API_KEY}&units=metric"
            forecast_url = f"{BASE_URL}/forecast?q={selected_city}&appid={API_KEY}&units=metric"

            try:
                current_response = requests.get(current_url).json()
                forecast_response = requests.get(forecast_url).json()

                if current_response.get("cod") == 200 and forecast_response.get("cod") == "200":
                    weather_data = {
                        "city": current_response["name"],
                        "country": current_response["sys"]["country"],
                        "temp_c": current_response["main"]["temp"],
                        "condition": current_response["weather"][0]["main"],   # like Rain, Clear, Clouds
                        "description": current_response["weather"][0]["description"].title(),
                        "icon": f"http://openweathermap.org/img/wn/{current_response['weather'][0]['icon']}@2x.png",
                        "humidity": current_response["main"]["humidity"],
                        "wind": current_response["wind"]["speed"],
                    }

                    forecast_data = []
                    added_dates = set()
                    for entry in forecast_response["list"]:
                        if "12:00:00" in entry["dt_txt"]:
                            date = datetime.strptime(entry["dt_txt"], "%Y-%m-%d %H:%M:%S").strftime("%Y-%m-%d")
                            if date not in added_dates:
                                forecast_data.append({
                                    "date": date,
                                    "avg_temp": entry["main"]["temp"],
                                    "condition": entry["weather"][0]["main"],
                                    "description": entry["weather"][0]["description"].title(),
                                    "icon": f"http://openweathermap.org/img/wn/{entry['weather'][0]['icon']}@2x.png",
                                })
                                added_dates.add(date)

            except Exception as e:
                print("Error:", e)

    return render_template("index.html",
                           weather=weather_data,
                           forecast=forecast_data,
                           cities=CITIES,
                           selected_city=selected_city)

if __name__ == "__main__":
    app.run(debug=True)
