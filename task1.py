import requests
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def fetch_weather_data():
    # Open-Meteo API endpoint (No API key required!)
    url = "https://api.open-meteo.com/v1/forecast"
    
    
    params = {
        "latitude": 28.4089,
        "longitude": 77.3178,
        "hourly": ["temperature_2m", "relative_humidity_2m"],
        "timezone": "Asia/Kolkata",
        "forecast_days": 3 
    }

    print("Fetching data from the public API...")
    response = requests.get(url, params=params)

    if response.status_code == 200:
        print("Data fetched successfully!\n")
        return response.json()
    else:
        print(f"Failed to fetch data. HTTP Status Code: {response.status_code}")
        return None

def create_dashboard(data):
    # Parse the JSON data into a Pandas DataFrame for easy manipulation
    hourly_data = data["hourly"]
    df = pd.DataFrame({
        "Time": pd.to_datetime(hourly_data["time"]),
        "Temperature (°C)": hourly_data["temperature_2m"],
        "Humidity (%)": hourly_data["relative_humidity_2m"]
    })

    
    sns.set_theme(style="darkgrid")

    # Create a dashboard layout with Matplotlib (1 row, 2 columns)
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))
    fig.suptitle("Local Environmental Dashboard (72-Hour Forecast)", fontsize=18, fontweight='bold')

    # Plot 1: Temperature Trend (Line Chart)
    sns.lineplot(
        data=df, x="Time", y="Temperature (°C)",
        ax=axes[0], color="coral", linewidth=2.5
    )
    axes[0].set_title("Hourly Temperature Trend", fontsize=14)
    axes[0].tick_params(axis='x', rotation=45)
    axes[0].set_xlabel("Date & Time")
    axes[0].set_ylabel("Temperature (°C)")

    # Plot 2: Relative Humidity (Area/Line Chart)
    sns.lineplot(
        data=df, x="Time", y="Humidity (%)",
        ax=axes[1], color="teal", linewidth=2.5
    )
    axes[1].fill_between(df["Time"], df["Humidity (%)"], color="teal", alpha=0.3)
    axes[1].set_title("Relative Humidity Levels", fontsize=14)
    axes[1].tick_params(axis='x', rotation=45)
    axes[1].set_xlabel("Date & Time")
    axes[1].set_ylabel("Humidity (%)")

    # Adjust layout to prevent overlapping text
    plt.tight_layout()
    
    # Render the dashboard
    plt.show()

if __name__ == "__main__":
    weather_data = fetch_weather_data()
    if weather_data:
        create_dashboard(weather_data)