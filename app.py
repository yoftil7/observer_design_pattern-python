from weather_station import WeatherStation
from observers import PhoneDisplay, BillboardDisplay

if __name__ == "__main__":
    station = WeatherStation()
    phone = PhoneDisplay()
    billbord = BillboardDisplay()

    station.add_observer(phone)
    station.add_observer(billbord)

    station.set_temprature(27)
    station.set_temprature(26)
