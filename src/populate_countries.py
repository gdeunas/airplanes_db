import os

import psycopg2
import requests
from dotenv import load_dotenv

load_dotenv()


def get_country_coordinates(country_name):
    """Получает координаты страны через Nominatim API"""
    url = "https://nominatim.openstreetmap.org/search"
    params = {"q": country_name, "format": "json", "limit": 1}
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        if data:
            return float(data[0]["lat"]), float(data[0]["lon"])
    except (requests.RequestException, ValueError, IndexError):
        pass
    return None, None


def populate_countries():
    conn = None
    cur = None
    countries = [
        "Russia",
        "Germany",
        "France",
        "USA",
        "Canada",
        "Japan",
        "Australia",
        "Brazil",
        "India",
        "South Africa",
        "China",
        "Italy",
    ]

    try:
        conn = psycopg2.connect(
            host=os.getenv("HOST"),
            database=os.getenv("DATABASE"),
            user=os.getenv("USER"),
            password=os.getenv("PASSWORD"),
        )
        cur = conn.cursor()

        for country in countries:
            lat, lon = get_country_coordinates(country)
            cur.execute(
                "INSERT INTO countries (name, latitude, longitude) VALUES (%s, %s, %s) ON CONFLICT (name) DO NOTHING",
                (country, lat, lon),
            )

        conn.commit()
        print(f"Успешно добавлено {len(countries)} стран!")

    except Exception as e:
        print(f"Ошибка: {e}")
    finally:
        if conn:
            cur.close()
            conn.close()


if __name__ == "__main__":
    populate_countries()
