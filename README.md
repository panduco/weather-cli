# 🌦️ Weather CLI

A beautiful, lightweight command-line tool to fetch real-time weather data and 5-day forecasts directly in your terminal. 

Built with Python, this tool features color-coded temperatures, ASCII art banners, and secure API key handling.

![Demo](https://img.shields.io/badge/Python-3.6%2B-blue) ![License](https://img.shields.io/badge/License-MIT-yellow)

## ✨ Features

- **Current Weather:** Get temperature, wind speed, and conditions for any city.
- **5-Day Forecast:** Plan ahead with a simple 5-day forecast view.
- **Visuals:**
  - **ASCII Art Banners:** City names displayed in stylish ASCII font.
  - **Color-Coded Temps:** Temperatures change color (Blue/Cold, Green/Pleasant, Red/Hot) automatically.
- **Secure:** Uses environment variables (`.env`) to keep your API keys safe.
- **Flexible Units:** Switch between Celsius and Fahrenheit effortlessly.

## 📸 Demo

*(Tip: Record a GIF of your terminal using [LICEcap](https://www.cockos.com/licecap/) and drag-drop the file here!)*

```text
   __                  __               __        
  / /_  ___  _____    / / ___  ___  ___/ /___  ___
 / __ \/ _ \/ ___/   / / / _ \/ _ \/ __  / __ \/ _ \
/ /_/ /  __/ /      / /_/  __/  __/ /_/ / /_/ /  __/
/_.___/\___/_/      /___/\___/\___/\__,_/ .___/\___/ 
                                       /_/          

Temperature: 12°C
Condition:   Scattered clouds
Wind Speed:  3.5 m/s
```

## 🛠️ Installation

### 1. Prerequisites
- Python 3.6 or higher.
- An API Key from [OpenWeatherMap](https://openweathermap.org/).
  - Sign up for free.
  - Go to "My API Keys" and copy your key.

### 2. Setup

**Clone the repository:**
```bash
git clone https://github.com/YOUR_USERNAME/weather-cli.git
cd weather-cli
```

**Create a Virtual Environment:**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

**Install Dependencies:**
```bash
pip install -r requirements.txt
```

**Configure API Key:**
1. Create a file named `.env` in the project root.
2. Add your API key to the file:
   ```text
   API_KEY=your_actual_api_key_here
   ```
   *(Note: Do not share this file or commit it to GitHub. It is ignored by `.gitignore`.)*

## 💻 Usage

### Get Current Weather
```bash
python weather.py "London"
```

### Get 5-Day Forecast
Use the `--forecast` flag:
```bash
python weather.py "London" --forecast
```

### Use Fahrenheit
Add the `-f` flag to any command:
```bash
python weather.py "New York" -f
python weather.py "New York" --forecast -f
```

## 📂 Project Structure

```
weather-cli/
├── weather.py        # Main application logic
├── requirements.txt  # Project dependencies
├── .env              # Secret API key (Local only)
├── .gitignore        # Ignores .env and venv
└── README.md         # Documentation
```

## 📜 License

This project is licensed under the MIT License.