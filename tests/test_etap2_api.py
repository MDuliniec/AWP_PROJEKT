from fastapi.testclient import TestClient

from app.main import app
from app.services import open_meteo


def test_activities_seeded():
    with TestClient(app) as client:
        r = client.get("/api/activities")
        assert r.status_code == 200
        names = {item["name"] for item in r.json()}
        assert {"Spacer", "Bieganie", "Rower"}.issubset(names)


def test_auth_register_login_me():
    with TestClient(app) as client:
        email = "student@example.com"
        reg = client.post(
            "/api/auth/register",
            json={"email": email, "username": "student1", "password": "secretpassword"},
        )
        assert reg.status_code == 201
        assert reg.json()["email"] == email

        dup = client.post(
            "/api/auth/register",
            json={"email": email, "username": "student1", "password": "secretpassword"},
        )
        assert dup.status_code == 400

        login = client.post(
            "/api/auth/login",
            json={"email": email, "password": "secretpassword"},
        )
        assert login.status_code == 200
        token = login.json()["access_token"]

        me = client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})
        assert me.status_code == 200
        assert me.json()["username"] == "student1"


def test_locations_and_weather_mocked(monkeypatch):
    def fake_geocoding(query: str, count: int = 10, language: str = "pl"):
        return [
            {
                "name": "Białystok",
                "country": "Polska",
                "admin1": "Podlaskie",
                "latitude": 53.1325,
                "longitude": 23.1688,
                "external_id": 776069,
            }
        ]

    def fake_forecast(latitude: float, longitude: float, days: int = 7):
        return {
            "current": {
                "temperature_2m": 12.5,
                "precipitation": 0.0,
                "wind_speed_10m": 14.2,
                "cloud_cover": 25.0,
                "weather_code": 1,
            },
            "daily": {
                "time": ["2026-12-19", "2026-12-20"],
                "temperature_2m_max": [13.0, 11.0],
                "temperature_2m_min": [6.0, 4.0],
                "precipitation_sum": [0.0, 1.2],
                "wind_speed_10m_max": [18.0, 22.0],
                "weather_code": [1, 3],
            },
        }

    monkeypatch.setattr("app.routers.locations.search_geocoding", fake_geocoding)
    monkeypatch.setattr("app.routers.weather.fetch_forecast", fake_forecast)

    with TestClient(app) as client:
        r = client.get("/api/locations/search", params={"q": "Białystok"})
        assert r.status_code == 200
        data = r.json()
        assert len(data) == 1
        assert data[0]["name"] == "Białystok"

        loc_detail = client.get("/api/locations/1")
        assert loc_detail.status_code == 200

        cur = client.get("/api/weather/current", params={"location_id": 1})
        assert cur.status_code == 200
        assert cur.json()["temp_avg"] == 12.5

        fc = client.get("/api/weather/forecast", params={"location_id": 1, "days": 2})
        assert fc.status_code == 200
        assert len(fc.json()) == 2
