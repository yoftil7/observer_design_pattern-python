# Observer Pattern – Weather Station 🌦️

This project demonstrates the **Observer Design Pattern** using a simple Weather Station example.

## Overview

- **WeatherStation (Subject)**: Keeps track of temperature and notifies all observers when it changes.
- **Observers (Subscribers)**: Classes like `PhoneDisplay` and `BillboardDisplay` that react to updates.

This follows the **Publisher–Subscriber model**:

- One subject → multiple observers.
- Observers "subscribe" for updates and are notified when data changes.

## Project Structure

observer_weather/
│── weather_station.py # Subject (publisher)
│── observers.py # Observer classes
│── app.py # Example usage
│── tests/
│ └── test_weather.py # Unit tests

## ▶️ Usage

Run the app:

```bash
python app.py
```

# Expected output:

📱 Phone shows: Current temperature is 25°C
🪧 Billboard shows: Current temperature is 25°C
📱 Phone shows: Current temperature is 30°C
🪧 Billboard shows: Current temperature is 30°C

# Running Tests

pytest -v

## What I Learned

How the Observer pattern decouples subject and observers.

How multiple subscribers can react to one publisher’s updates.

Practical use cases like weather stations, notifications, or event-driven systems.
