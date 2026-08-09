"""
Week 7 - Weather ETL Pipeline
AnalystLab Africa Data Analytics Internship - Batch B

Extract -> Transform -> Load -> Analyse

API key:
    Set the OPENWEATHER_API_KEY environment variable before running.
"""

import os
from pathlib import Path
from datetime import datetime, timezone

import requests
import pandas as pd

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
CITIES = ["Johannesburg", "Cape Town", "Durban"]
OUTPUT_FILE = Path("data/processed/processed_weather_data.csv")


def extract_weather(city: str, api_key: str) -> dict:
    """Extract current weather data for one city."""
    params = {
        "q": f"{city},ZA",
        "appid": api_key,
        "units": "metric",
    }

    response = requests.get(BASE_URL, params=params, timeout=20)
    response.raise_for_status()
    return response.json()


def transform_weather(raw_data: list[dict]) -> pd.DataFrame:
    """Flatten and clean the raw API responses."""
    rows = []

    for item in raw_data:
        rows.append({
            "city": item.get("name"),
            "country": item.get("sys", {}).get("country"),
            "temperature_c": item.get("main", {}).get("temp"),
            "feels_like_c": item.get("main", {}).get("feels_like"),
            "humidity_pct": item.get("main", {}).get("humidity"),
            "weather_condition": item.get("weather", [{}])[0].get("main"),
            "weather_description": item.get("weather", [{}])[0].get("description"),
            "wind_speed_mps": item.get("wind", {}).get("speed"),
            "pressure_hpa": item.get("main", {}).get("pressure"),
            "observation_time_utc": (
                datetime.fromtimestamp(item["dt"], tz=timezone.utc)
                .strftime("%Y-%m-%d %H:%M:%S UTC")
                if item.get("dt") else None
            ),
            "extracted_at_utc": datetime.now(timezone.utc).strftime(
                "%Y-%m-%d %H:%M:%S UTC"
            ),
        })

    df = pd.DataFrame(rows)

    numeric_columns = [
        "temperature_c",
        "feels_like_c",
        "humidity_pct",
        "wind_speed_mps",
        "pressure_hpa",
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    return df


def load_weather(df: pd.DataFrame, output_file: Path) -> None:
    """Save transformed data to CSV."""
    output_file.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_file, index=False)


def analyse_weather(df: pd.DataFrame) -> None:
    """Print basic analysis findings."""
    hottest = df.loc[df["temperature_c"].idxmax()]
    coolest = df.loc[df["temperature_c"].idxmin()]
    most_humid = df.loc[df["humidity_pct"].idxmax()]
    windiest = df.loc[df["wind_speed_mps"].idxmax()]

    print("\nKEY FINDINGS")
    print("-" * 50)
    print(f"Hottest city: {hottest['city']} ({hottest['temperature_c']:.1f} °C)")
    print(f"Coolest city: {coolest['city']} ({coolest['temperature_c']:.1f} °C)")
    print(f"Highest humidity: {most_humid['city']} ({most_humid['humidity_pct']:.0f}%)")
    print(f"Highest wind speed: {windiest['city']} ({windiest['wind_speed_mps']:.1f} m/s)")
    print("\nWeather conditions:")
    for _, row in df.iterrows():
        print(f"- {row['city']}: {row['weather_condition']} ({row['weather_description']})")


def main() -> None:
    api_key = os.getenv("OPENWEATHER_API_KEY")

    if not api_key:
        raise ValueError(
            "OPENWEATHER_API_KEY is not set. Add your OpenWeather API key "
            "to your environment before running the pipeline."
        )

    print("Starting weather ETL pipeline...")
    print("EXTRACT")

    raw_data = []

    for city in CITIES:
        try:
            item = extract_weather(city, api_key)
            raw_data.append(item)
            print(f"✓ {city}")
        except requests.exceptions.RequestException as error:
            print(f"✗ {city}: {error}")

    if not raw_data:
        raise RuntimeError("No weather data was successfully extracted.")

    print("\nTRANSFORM")
    weather_df = transform_weather(raw_data)
    print(weather_df)

    print("\nLOAD")
    load_weather(weather_df, OUTPUT_FILE)
    print(f"✓ Saved to {OUTPUT_FILE.resolve()}")

    print("\nANALYSE")
    analyse_weather(weather_df)

    print("\nPipeline completed successfully.")


if __name__ == "__main__":
    main()
