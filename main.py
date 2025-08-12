import requests
from datetime import datetime
import os

DATE = datetime.now().strftime("%d/%m/%Y")
TIME = datetime.now().time().strftime("%H:%M:%S")

exercise = input("Tell me which exercise you did?")

nutrition_app_id = os.getenv("nutrition_app_id")
nutrition_app_key = os.getenv("nutrition_app_key")

header = {
    "x-app-id": nutrition_app_id,
    "x-app-key": nutrition_app_key
}

body = {
    "query": exercise
}

url = "https://trackapi.nutritionix.com"
end_point = "/v2/natural/exercise"

response = requests.post(headers=header, url=f"{url}{end_point}", json=body)
# Be careful! When you post to the api, you use json format as a body. Don't use params etc...
data = response.json()

duration = ""
calories = ""
for item in data['exercises']:
    exercise_name = item['name']
    duration = item['duration_min']
    calories = item['nf_calories']
    exercise = exercise_name

url_google_sheet = os.getenv("URL_GOOGLE_SHEET")  # your google sheet

authorization = os.getenv("Authorization")

header_authorization = {
    "Authorization": authorization
}

body = {
    "workout": {
        "date": DATE,
        "time": TIME,
        "exercise": exercise.capitalize(),
        "duration": duration,
        "calories": calories
    }
}

print(body)
response_post = requests.post(headers=header_authorization, url=url_google_sheet, json=body)
print(response_post.text)
