import requests
from datetime import datetime
from dotenv import load_dotenv
import os

load_dotenv()

APP_ID = os.getenv("APP_ID")
API_KEY = os.getenv("API_KEY")
NUTRI_ENDPOINT = os.getenv("NUTRI_ENDPOINT")
SHEETY_ENDPOINT = os.getenv("SHEETY_ENDPOINT")
BEARER_TOKEN = os.getenv("BEARER_AUTH")

# Post the day's workout using Nutrition and Exercise API, use response to retrieve calories, exercise e.t.c:
HEADERS = {"x-app-id": APP_ID, "x-app-key": API_KEY}
BODY={
    "query": input("What exercise did you do today? "),
    "weight_kg": 58,
    "height_cm": 166,
    "age": 25,
    "gender": "female"
}

response = requests.post(
    url=NUTRI_ENDPOINT,
    headers=HEADERS,
    json=BODY
)

nutrition_response = response.json()
exercise = nutrition_response["exercises"][0]["name"]
duration = nutrition_response["exercises"][0]["duration_min"]
calories = nutrition_response["exercises"][0]["nf_calories"]

# Google sheets integration with sheety to post the workout in my Google sheets:
HEADER = {"Authorization": f"Bearer {BEARER_TOKEN}",
          "Content-Type": "application/json"}


today = datetime.today().strftime("%d/%m/%Y")
time = datetime.now().strftime("%H:%M:%S")
PAYLOAD = {
    "workout": {
        "date": today,
        "time": time,
        "exercise": exercise.capitalize(),
        "duration": duration,
        "calories": calories,
    }
}

response = requests.post(
    url=SHEETY_ENDPOINT,
    headers=HEADER,
    json=PAYLOAD
)