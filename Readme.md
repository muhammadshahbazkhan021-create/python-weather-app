#  Python Weather App

A simple command-line weather app built with Python that fetches real-time weather data using the OpenWeatherMap API.

---

##  Features

- User enters any city name
- Fetches live weather data from OpenWeatherMap API
- Displays temperature, feels-like, conditions, humidity, wind speed, and visibility
- Supports Metric (°C) and Imperial (°F) units
- Handles errors gracefully (invalid city, bad API key, no internet)

---

## 🛠 Skills Used

| Skill                | Description |
|-------|----------------------------------------------------------------------|
| **APIs**             | HTTP GET requests to OpenWeatherMap REST API |
| **JSON**             | Parsing API response with Python's `json` / `.json()` |
| **requests library** | Fetching data, handling status codes, timeouts |
| **Error Handling**   | HTTPError, ConnectionError, Timeout exceptions |

---

##  Project Structure

---


python-weather-app/
│
├── notebook/
│   └── weather_app.py
│
├── output/
│   └── image/
│
└── README.md

---

## Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/your-username/python-weather-app.git
cd python-weather-app
```

### 2. Install dependencies
```bash
pip install requests
```

### 3. Get a free API key
- Sign up at [openweathermap.org](https://openweathermap.org)
- Go to **My API Keys** after login
- Copy your key (takes 10–15 minutes to activate)

### 4. Add your API key
Open `weather_app.py` and replace:
```python
API_KEY = "YOUR_API_KEY_HERE"
```
with your actual key:
```python
API_KEY = "your_real_key_here"
```

---

##  How to Run

```bash
python weather_app.py
```

### Sample Output

```
========================================
        Python Weather App
========================================

Temperature units:
  1. Metric   (°C / m/s)
  2. Imperial (°F / mph)
Choose [1/2, default 1]: 1

Enter city name (or 'quit' to exit): London

----------------------------------------
  📍  London, GB
----------------------------------------
  🌡   Temperature  : 12.0°C  (feels like 10.0°C)
  ☁   Conditions   : Light Rain
  💧  Humidity      : 72%
  🔵  Pressure      : 1013 hPa
  💨  Wind          : 5.1 m/s  at 210°
  👁   Visibility    : 8.0 km
----------------------------------------
```

---

## 🔑 API Reference

This project uses the [OpenWeatherMap Current Weather API](https://openweathermap.org/current).

- **Endpoint:** `https://api.openweathermap.org/data/2.5/weather`
- **Method:** GET
- **Free tier:** 60 calls/minute

---

##  Dependencies

- Python 3.x
- `requests` library

---

##  Author

**Muhammad Shahbaz Khan** — Built as part of a Python API & JSON course project.
