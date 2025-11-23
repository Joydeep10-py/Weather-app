import tkinter as tk
from tkinter import messagebox
import requests


def get_weather():
    city = city_entry.get().strip()

    if not city:
        messagebox.showwarning("Input Error", "Please enter a city name!")
        return

    #API connection
    api_key = "cfb742418dfdfd0999c25c0300a3f32e"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=imperial"

    try:
        response = requests.get(url)
        data = response.json()

        if data['cod'] == '404':
            messagebox.showerror("Error", f"City not found: {data.get('message', 'Unknown error')}")
        else:
            weather = data['weather'][0]['main']
            humidity = data['main']['humidity']
            temp = data['main']['temp']
            description = data['weather'][0]['description']
            city_name = data['name']
        #API connection ends

            city_label.config(text=city_name)
            temp_label.config(text=f"{temp}°F")
            humidity_label.config(text=f"Humidity: {humidity}%")
            desc_label.config(text=description)


            if 'cloud' in description.lower():
                weather_frame.config(bg='#87CEEB')
            elif 'rain' in description.lower():
                weather_frame.config(bg='#778899')
            elif 'clear' in description.lower():
                weather_frame.config(bg='#FFD700')
            else:
                weather_frame.config(bg='#87CEEB')

    except requests.exceptions.RequestException as e:
        messagebox.showerror("Connection Error", "Unable to fetch weather data. Check your internet connection.")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {str(e)}")


# Create main window
root = tk.Tk()
root.title("Weather App")
root.geometry("500x600")
root.config(bg='#f0f0f0')


input_frame = tk.Frame(root, bg='#f0f0f0')
input_frame.pack(pady=20)

city_entry = tk.Entry(input_frame, font=('Arial', 16), width=20, relief=tk.SOLID, bd=2)
city_entry.pack(side=tk.LEFT, padx=10)
city_entry.insert(0, "Miami")

get_weather_btn = tk.Button(input_frame, text="Get Weather", font=('Arial', 14, 'bold'),
                            bg='#4CAF50', fg='white', relief=tk.RAISED, bd=3,
                            padx=20, pady=10, cursor='hand2', command=get_weather)
get_weather_btn.pack(side=tk.LEFT)

# Weather display frame
weather_frame = tk.Frame(root, bg='#87CEEB', width=400, height=450, relief=tk.RAISED, bd=5)
weather_frame.pack(pady=20)
weather_frame.pack_propagate(False)


city_label = tk.Label(weather_frame, text="Miami", font=('Arial', 36, 'bold'),
                      bg='#87CEEB', fg='#333333')
city_label.pack(pady=(40, 10))

# Temperature label
temp_label = tk.Label(weather_frame, text="60.3°F", font=('Arial', 48, 'bold'),
                      bg='#87CEEB', fg='#333333')
temp_label.pack(pady=10)

# Humidity label
humidity_label = tk.Label(weather_frame, text="Humidity: 81%", font=('Arial', 16),
                          bg='#87CEEB', fg='#333333')
humidity_label.pack(pady=10)

# Description label
desc_label = tk.Label(weather_frame, text="overcast clouds", font=('Arial', 18, 'italic'),
                      bg='#87CEEB', fg='#333333')
desc_label.pack(pady=10)

# Weather icon
icon_label = tk.Label(weather_frame, text="☁", font=('Arial', 80),
                      bg='#87CEEB', fg='#333333')
icon_label.pack(pady=20)

# Instructions label
instructions = tk.Label(root, text="Enter a city name and click 'Get Weather' to see current conditions",
                        font=('Arial', 10), bg='#f0f0f0', fg='#666666')
instructions.pack(pady=10)

root.mainloop()