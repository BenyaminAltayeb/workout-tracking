import requests
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

AP_ID = os.environ["AP_ID"]
API_KEY = os.environ["API_KEY"]
SHEETY_KEY = os.environ["SHEETY_KEY"]
NUTRITION_ENDPOINT = "https://app.100daysofpython.dev/v1/nutrition/natural/exercise"
SHEETY_ENDPOINT = os.environ["SHEETY_ENDPOINT"]
workout_params = {
"query": "ran for 45 minutes",
    "weight_kg": 75,
    "height_cm": 185,
    "age": 35,
    "gender": "male",
}
headers = {
    "x-app-id": AP_ID,
    "x-app-key": API_KEY,
}
response = requests.post(url=NUTRITION_ENDPOINT, json=workout_params, headers=headers)
result = response.json()
print(result)
today_date = datetime.today().strftime("%d/%m/%Y")
now_time = datetime.today().strftime("%X")
for exercise in result["exercises"]:
    sheet_inputs = {
        "workout": {
            "date": today_date,
            "time": now_time,
            "exercise": exercise["name"].title(),
            "duration": exercise["duration_min"],
            "calories": exercise["nf_calories"]
        }
    }
sheet_headers = {
    "Authorization": f"Bearer {SHEETY_KEY}"
}
sheet_response = requests.post(
    url=SHEETY_ENDPOINT,
    json=sheet_inputs,
    headers=sheet_headers
)
print(sheet_response.text)