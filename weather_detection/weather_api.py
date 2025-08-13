import requests
import json
import os
from dotenv import load_dotenv

# lädt Umgebungsvariablen aus der .env-Datei
load_dotenv()

# Basis URLs für OpenWeatherMap API
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

# API-Key aus Umgebungsvariablen lesen
API_KEY = os.getenv("OPENWEATHER_API_KEY")
if not API_KEY:
    raise ValueError("API key nicht gefunden! Bitte .env überprüfen.")

def fetch_data(url, params):
    """
    Führt einen GET-Request zur OpenWeatherMap API aus.
    Behandelt typische Status-Codes und Fehlerfälle.
    Gibt die JSON-Antwort zurück oder None bei Fehlern.
    """
    try:
        response  = requests.get(url, params=params, timeout=10)
    except requests.exceptions.Timeout:
        print("Timeout - API did not respond.")
        return None
    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}")
        return None

    # Erfolgreiche Antwort
    if response.status_code == 200:
        return response.json()

    # Typische Benutzerfehler behandeln
    if response.status_code == 401:
        print("Unauthorized - check your API key.")
        return None
    elif response.status_code == 404:
        print("City not found - check spelling.")
        return None

    # Ansonsten Code und Text der Antwort ausgeben
    print(f"Request failed. Status: {response.status_code}")
    print(response.text)
    return None


def get_weather(city):
    """
    Holt aktuelle Wetterdaten für eine Stadt.
    Gibt ein Dictionary mit Stadtname, Temperatur und Wetterbeschreibung zurück.
    """
    data = fetch_data(BASE_URL, {'q': city, 'appid': API_KEY, 'units': 'metric', 'lang': 'de'})
    if data:
        return {
            'city': data['name'],
            'temperature': data['main']['temp'],
            'description': data['weather'][0]['description'],
        }

def get_forecast(city):
    """
    Holt eine 5-Tage-Wettervorhersage für eine Stadt.
    Gibt eine Liste von Dictionaries mit Zeit, Temperatur und Wetterbeschreibung zurück.
    """
    data = fetch_data(FORECAST_URL, {'q': city, 'appid': API_KEY, 'units': 'metric', 'lang': 'de'})
    if data:
        return [
            {'zeit': entry['dt_txt'], 'temp': entry['main']['temp'], 'wetter': entry['weather'][0]['description']}
            for entry in data['list'][:5]
        ]