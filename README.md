# Week 7 – Weather ETL Pipeline

## AnalystLab Africa Data Analytics Internship – Batch B

### Project Overview

This project demonstrates a basic ETL (Extract, Transform, Load) pipeline using real-time weather data from the OpenWeather Current Weather API.

The pipeline:

1. Extracts current weather data for Johannesburg, Cape Town and Durban.
2. Transforms nested JSON into a clean Pandas DataFrame.
3. Loads the processed dataset into a CSV file.
4. Performs basic comparisons of temperature, humidity, wind speed and weather conditions.

## Data Source

OpenWeather Current Weather API:
https://openweathermap.org/api

The API provides current weather observations in JSON format. This project requests metric units so temperature is measured in degrees Celsius and wind speed is measured in metres per second.

## Tools Used

- Python
- Pandas
- Requests
- Matplotlib
- Jupyter Notebook
- OpenWeather API
- Git/GitHub

## ETL Process

### 1. Extract

Python's `requests` library sends API requests to OpenWeather for:

- Johannesburg
- Cape Town
- Durban

The API key is supplied securely through the `OPENWEATHER_API_KEY` environment variable.

### 2. Transform

The raw JSON responses are transformed by:

- Flattening nested JSON fields.
- Selecting relevant weather attributes.
- Renaming fields into analysis-friendly column names.
- Converting numerical columns to numeric data types.
- Converting Unix timestamps to readable UTC timestamps.
- Checking for missing values.

### 3. Load

The transformed DataFrame is saved to:

`data/processed/processed_weather_data.csv`

### 4. Analyse

The pipeline identifies:

- Hottest city.
- Coolest city.
- City with the highest humidity.
- City with the highest wind speed.
- Weather condition reported for each city.

The findings are generated dynamically from the API response because weather conditions change over time.

## Dataset Fields

| Column | Description |
|---|---|
| city | City name |
| country | Country code |
| temperature_c | Current temperature in °C |
| feels_like_c | Feels-like temperature in °C |
| humidity_pct | Relative humidity |
| weather_condition | General weather group |
| weather_description | Detailed weather description |
| wind_speed_mps | Wind speed in metres per second |
| pressure_hpa | Atmospheric pressure in hPa |
| observation_time_utc | Weather observation timestamp |
| extracted_at_utc | Time the pipeline extracted the data |

## How to Run

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd week7-weather-etl-pipeline
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the API key

Create an environment variable called:

`OPENWEATHER_API_KEY`

Do not commit your API key to GitHub.

### 4. Run the Python pipeline

```bash
python weather_etl_pipeline.py
```

Or open:

`Week_7_Weather_ETL_Pipeline.ipynb`

and run the notebook from top to bottom.

## Expected Output

After a successful run, the project creates:

`data/processed/processed_weather_data.csv`

The notebook also displays temperature and humidity comparison charts and prints the key findings.

## Key Findings

Because the project uses current weather observations, the numerical findings are intentionally generated when the pipeline runs rather than being hard-coded into this README.

After running the pipeline, record:

- Hottest city: ______
- Coolest city: ______
- Highest humidity: ______
- Highest wind speed: ______
- Weather conditions: ______

## Challenges Faced

- Working with nested JSON API responses.
- Understanding API authentication using an API key.
- Converting timestamps into a readable format.
- Handling HTTP/API errors.
- Protecting API credentials from accidental publication.
- Designing the pipeline so that it can be rerun with fresh weather data.

## What I Learned

This project helped me understand how data can be collected automatically from an external API and converted into a structured dataset for analysis. I learned that an ETL pipeline separates data collection, cleaning/transformation and storage into clear stages. I also learned the importance of API error handling, data validation, reproducibility and secure credential management.

## Project Structure

```text
week7-weather-etl-pipeline/
│
├── Week_7_Weather_ETL_Pipeline.ipynb
├── weather_etl_pipeline.py
├── requirements.txt
├── README.md
├── .gitignore
└── data/
    └── processed/
        └── processed_weather_data.csv
```

## Demo Video

Add your video link here after recording:

`DEMO_VIDEO_LINK`

## LinkedIn Post

Add your LinkedIn post link here after publishing:

`LINKEDIN_POST_LINK`
