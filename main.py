import tkinter as tk

import requests
from dotenv import load_dotenv

import os

load_dotenv()
API_KEY = os.getenv("API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather():
    city = city_entry.get()
    if not city:
        result_label.config(text="Введіть назву міста!")
        return
    
    url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric&lang=ua"
    response = requests.get(url)
    data = response.json()

    if data.get("cod") != 200:
        result_label.config(text="Помилка: Місто не знайдено")
    else:
        temp = data["main"]["temp"]
        feels = data["main"]["feels_like"]
        description = data["weather"][0]["description"]
        result_label.config(text=f"Погода в {city}:\n{temp}°C, відчувається як {feels}°C\n{description}")

root = tk.Tk()
root.title("Погода")
root.geometry("400x300")

city_entry = tk.Entry(root, font=("Arial", 14))
city_entry.pack(pady=10)

get_button = tk.Button(root, text="Отримати погоду", command=get_weather)
get_button.pack(pady=5)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=20)

root.mainloop()
