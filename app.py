import os
import requests
from flask import Flask, render_template, request
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

OWM_API_URL = "https://api.openweathermap.org/data/2.5/weather"


@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    error = None

    if request.method == "POST":
        city = request.form.get("city", "").strip()
        api_key = os.environ.get("OWM_API_KEY", "")

        if not city:
            error = "Please enter a city name."
        elif not api_key or api_key == "your_api_key_here":
            error = "API key not configured. Add your OWM_API_KEY to the .env file."
        else:
            try:
                resp = requests.get(
                    OWM_API_URL,
                    params={"q": city, "appid": api_key, "units": "metric"},
                    timeout=5,
                )
                if resp.status_code == 200:
                    data = resp.json()
                    weather = {
                        "city": data["name"],
                        "country": data["sys"]["country"],
                        "temp": round(data["main"]["temp"]),
                        "feels_like": round(data["main"]["feels_like"]),
                        "description": data["weather"][0]["description"].title(),
                        "icon": data["weather"][0]["icon"],
                        "humidity": data["main"]["humidity"],
                        "wind": round(data["wind"]["speed"]),
                    }
                elif resp.status_code == 404:
                    error = f'City "{city}" not found. Check the spelling and try again.'
                elif resp.status_code == 401:
                    error = "Invalid API key. Check your OWM_API_KEY in the .env file."
                else:
                    error = f"Unexpected error from weather service (status {resp.status_code})."
            except requests.exceptions.Timeout:
                error = "Request timed out. Check your internet connection."
            except requests.exceptions.RequestException:
                error = "Could not connect to the weather service."

    return render_template("index.html", weather=weather, error=error)


if __name__ == "__main__":
    app.run(debug=True)
