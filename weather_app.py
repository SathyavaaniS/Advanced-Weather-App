import tkinter as tk
from tkinter import messagebox
import requests


API_KEY = "aa58ab437dedd1b9e6e8da155bde412d"


def get_weather():

    city = city_entry.get()

    if city == "":
        messagebox.showerror(
            "Error",
            "Please enter a city name"
        )
        return

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:

        response = requests.get(url)

        data = response.json()

        if data["cod"] != 200:

            messagebox.showerror(
                "Error",
                "City not found"
            )
            return

        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        wind = data["wind"]["speed"]
        condition = data["weather"][0]["description"]

        result_label.config(
            text=f"""
City: {city}

Temperature: {temp} °C

Humidity: {humidity} %

Wind Speed: {wind} m/s

Condition: {condition}
"""
        )

    except:

        messagebox.showerror(
            "Error",
            "Network Error"
        )


root = tk.Tk()

root.title("Advanced Weather App")
root.geometry("500x500")
root.config(bg="#1E3A5F")

title = tk.Label(
    root,
    text="Advanced Weather App",
    font=("Arial", 22, "bold"),
    bg="#1E3A5F",
    fg="white"
)

title.pack(pady=20)


city_entry = tk.Entry(
    root,
    width=30,
    font=("Arial", 14)
)

city_entry.pack(pady=20)


search_btn = tk.Button(
    root,
    text="Get Weather",
    command=get_weather,
    bg="#4CAF50",
    fg="white",
    width=20,
    font=("Arial", 12)
)

search_btn.pack(pady=10)

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 14),
    bg="#1E3A5F",
    fg="white",
    justify="left"
)

result_label.pack(pady=30)

root.mainloop()