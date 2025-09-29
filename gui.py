import pandas as pd
import tkinter as tk
from tkinter import messagebox

# Load datasets
df_locations = pd.read_excel("C:\\Users\\Ritvik\\Downloads\\archive (1)\\Location information.xlsx")
df_weather = pd.read_excel("C:\\Users\\Ritvik\\Downloads\\archive (1)\\Weather data.xlsx")

# Merge datasets on 'last_updated_epoch'
df = pd.merge(df_locations, df_weather, on="last_updated_epoch")

# Tkinter GUI
def get_weather():
    location = entry.get().strip()
    
    # Search location
    result = df[df['location_name'].str.lower() == location.lower()]
    
    if result.empty:
        messagebox.showerror("Not Found", f"No weather data found for '{location}'.")
    else:
        row = result.iloc[0]
        weather_info = (
            f"Location: {row['location_name']}, {row['region']}\n"
            f"Temperature: {row['temperature_celsius']} °C\n"
            f"Humidity: {row['humidity']} %\n"
            f"Wind: {row['wind_kph']} kph {row['wind_direction']}\n"
            f"Pressure: {row['pressure_mb']} mb\n"
            f"Precipitation: {row['precip_mm']} mm\n"
            f"Cloud: {row['cloud']} %\n"
            f"Feels Like: {row['feels_like_celsius']} °C"
        )
        messagebox.showinfo("Weather Info", weather_info)

# GUI Window
root = tk.Tk()
root.title("Weather Prediction App")

label = tk.Label(root, text="Enter Location Name:", font=("Arial", 12))
label.pack(pady=5)

entry = tk.Entry(root, font=("Arial", 12), width=30)
entry.pack(pady=5)

button = tk.Button(root, text="Get Weather", command=get_weather, font=("Arial", 12))
button.pack(pady=10)

root.mainloop()
