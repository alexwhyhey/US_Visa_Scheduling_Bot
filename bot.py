from flask import Flask, request
from datetime import datetime
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

date_of_consultation = "2027-08-19"

def is_year_2027_or_earlier(date_str):
    year = int(date_str.split('-')[0])
    return year <= 2027

def is_date_earlier(date_str):
    year_new, month_new, day_new = map(int, date_str.split('-'))
    year_existing, month_existing, day_existing = map(int, date_of_consultation.split('-'))
    return (year_new < year_existing or
            (year_new == year_existing and month_new < month_existing) or
            (year_new == year_existing and month_new == month_existing and day_new < day_existing))

def send_telegram_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    requests.post(url, json={
        "chat_id": CHAT_ID,
        "text": text
    })

@app.post("/remind")
def create_reminder():
    data = request.json

    text = ""
    new_dates = []
    dates_2027_or_earlier = []

    for obj in data:
        date = obj['date']

        if is_date_earlier(date):
            new_dates.append(date)

        if is_year_2027_or_earlier(date):
            dates_2027_or_earlier.append(date)

        

    if new_dates:
        text = "Новые доступные даты:\n - " + "\n - ".join(new_dates)
        send_telegram_message(text)

    if dates_2027_or_earlier:
        text = "Доступные даты в 2027 году или ранее:\n - " + "\n - ".join(dates_2027_or_earlier)
        send_telegram_message(text)

    return "OK", 200


if __name__ == "__main__":
    app.run(port=5000)