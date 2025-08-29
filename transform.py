import pandas as pd
import json
import os

def transform_weather(input_path="data/raw/weather.json", output_path="data/processed/weather.csv"):
    # Ensure output directories exist
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Load raw JSON
    with open(input_path, "r") as f:
        raw_data = json.load(f)

    # Example: Assume JSON from Open-Meteo API
    hourly = raw_data["hourly"]

    # Build DataFrame
    df = pd.DataFrame({
        "timestamp": hourly["time"],
        "temperature": hourly["temperature_2m"],
        "humidity": hourly["relative_humidity_2m"],
        "windspeed": hourly["windspeed_10m"]
    })

    # Basic cleaning
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df = df.dropna()

    # Save as CSV
    df.to_csv(output_path, index=False)
    print(f" Weather data transformed and saved to {output_path}")

if __name__ == "__main__":
    transform_weather()
