import pytest
from weather_detection.weather_api import get_weather, get_forecast

def test_get_weather_returns_dict_or_none():
    """
    Prüft, ob get_weather ein Dictionary mit Wetterdaten oder None zurückgibt.
    """
    result = get_weather("Berlin")
    if result is not None:
        assert "city" in result
        assert "temperature" in result
        assert "description" in result

def test_get_forecast_returns_list_or_none():
    """
    Prüft, ob get_forecast eine Liste von Wettervorhersagen oder None zurückgibt.
    """
    result = get_forecast("Berlin")
    if result is not None:
        assert isinstance(result, list)
        if result:  # wenn Liste nicht leer
            entry = result[0]
            assert "zeit" in entry
            assert "temp" in entry
            assert "wetter" in entry
