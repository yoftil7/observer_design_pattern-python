import pytest
from weather_station import WeatherStation
from observers import PhoneDisplay, BillboardDisplay


class TestObserverPattern:

    def test_add_and_notify_observers(self, capsys):
        station = WeatherStation()
        phone = PhoneDisplay()
        billboard = BillboardDisplay()

        station.add_observer(phone)
        station.add_observer(billboard)

        station.set_temperature(27)

        # Capture output
        captured = capsys.readouterr()
        assert "📱 Phone shows: Current temperature is 27°C" in captured.out
        assert "🪧 Billboard shows: Current temperature is 27°C" in captured.out

    def test_remove_observer(self, capsys):
        station = WeatherStation()
        phone = PhoneDisplay()
        station.add_observer(phone)

        # Remove phone
        station.remove_observer(phone)
        station.set_temperature(18)

        captured = capsys.readouterr()
        # No output since phone was removed
        assert "Phone" not in captured.out
