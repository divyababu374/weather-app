import tkinter as tk
from tkinter import messagebox
import requests

# 🔑 Replace with your API key
API_KEY = "6977af27d5e20337db95ea0590ecf057"

# ---------------- FUNCTION ----------------
def get_weather():
    city = city_entry.get().strip()

    if city == "":
        messagebox.showwarning("Input Error", "Please enter a place")
        return

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        print(data)  # debug

        if str(data.get("cod")) != "200":
            result_city.config(text="City not found ❌")
            result_temp.config(text="")
            result_extra.config(text=data.get("message"))
            return

        # Data
        temp_c = data["main"]["temp"]
        temp_f = (temp_c * 9/5) + 32
        humidity = data["main"]["humidity"]
        wind = data["wind"]["speed"]
        condition = data["weather"][0]["description"]

        # Update UI
        result_city.config(text=city.title())
        result_temp.config(text=f"{temp_c:.1f}°C  |  {temp_f:.1f}°F")
        result_extra.config(
            text=f"{condition.title()}\nHumidity: {humidity}%   Wind: {wind} m/s"
        )

        # Dynamic background color
        if "clear" in condition:
            root.configure(bg="#f7b733")
            card.configure(bg="#ffcc70")
        elif "cloud" in condition:
            root.configure(bg="#6c757d")
            card.configure(bg="#adb5bd")
        elif "rain" in condition:
            root.configure(bg="#2a5298")
            card.configure(bg="#4e73df")
        else:
            root.configure(bg="#1e1e2f")
            card.configure(bg="#2c2f4a")

    except:
        messagebox.showerror("Error", "Unable to fetch weather")


# ---------------- GUI ----------------
root = tk.Tk()
root.title("Weather App Pro")
root.geometry("420x520")
root.resizable(False, False)
root.configure(bg="#1e1e2f")

# Main Card
card = tk.Frame(root, bg="#2c2f4a", bd=0)
card.place(relx=0.5, rely=0.5, anchor="center", width=360, height=450)

# Title
title = tk.Label(card, text="🌦 Weather App",
                 font=("Helvetica", 22, "bold"),
                 bg="#2c2f4a", fg="white")
title.pack(pady=15)

# Entry
city_entry = tk.Entry(card,
                      font=("Arial", 15),
                      justify="center",
                      bg="#3b3f5c",
                      fg="white",
                      bd=0,
                      insertbackground="white")
city_entry.pack(pady=10, ipady=8, ipadx=10)

# Button
btn = tk.Button(card,
                text="Check Weather",
                font=("Arial", 13, "bold"),
                bg="#22c55e",
                fg="white",
                activebackground="#16a34a",
                bd=0,
                padx=15,
                pady=8,
                command=get_weather)
btn.pack(pady=15)

# Weather Display Card
display = tk.Frame(card, bg="#1e213a")
display.pack(pady=10, fill="both", expand=True)

# City Name
result_city = tk.Label(display,
                       text="Enter a City",
                       font=("Helvetica", 18, "bold"),
                       bg="#1e213a", fg="white")
result_city.pack(pady=10)

# Temperature
result_temp = tk.Label(display,
                       text="",
                       font=("Helvetica", 24, "bold"),
                       bg="#1e213a", fg="#22c55e")
result_temp.pack(pady=5)

# Extra Info
result_extra = tk.Label(display,
                        text="",
                        font=("Arial", 12),
                        bg="#1e213a", fg="white",
                        justify="center")
result_extra.pack(pady=10)

# Footer
footer = tk.Label(root,
                  text="Powered by OpenWeather",
                  font=("Arial", 8),
                  bg="#1e1e2f", fg="gray")
footer.pack(side="bottom", pady=5)

root.mainloop()





