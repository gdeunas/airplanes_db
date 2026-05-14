import os

import psycopg2
import requests
from dotenv import load_dotenv

load_dotenv()


def get_airplanes_data():
    """Получает данные о самолётах через Opensky API"""
    url = "https://opensky-network.org/api/states/all"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data.get("states", []) if data else []
    except requests.RequestException:
        return []


def populate_airplanes():
    conn = None
    cur = None
    try:
        conn = psycopg2.connect(
            host=os.getenv("HOST"),
            database=os.getenv("DATABASE"),
            user=os.getenv("USER"),
            password=os.getenv("PASSWORD"),
        )
        cur = conn.cursor()

        airplanes = get_airplanes_data()
        for airplane in airplanes:
            # Упрощённая логика: берём первую страну из списка (в реальности нужна геопривязка)
            country_id = (
                1  # В реальном проекте — логика определения страны по координатам
            )

            cur.execute(
                """INSERT INTO airplanes
                (icao24, callsign, origin_country, latitude, longitude, altitude, velocity, country_id)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (icao24) DO UPDATE SET
                callsign = EXCLUDED.callsign,
                latitude = EXCLUDED.latitude,
                longitude = EXCLUDED.longitude,
                altitude = EXCLUDED.altitude,
                velocity = EXCLUDED.velocity,
                country_id = EXCLUDED.country_id,
                last_seen = CURRENT_TIMESTAMP""",
                (
                    airplane[0],
                    airplane[1],
                    airplane[2],
                    airplane[6],
                    airplane[5],
                    airplane[7],
                    airplane[9],
                    country_id,
                ),
            )

        conn.commit()
        print(f"Успешно обновлено {len(airplanes)} записей о самолётах!")

    except Exception as e:
        print(f"Ошибка: {e}")
    finally:
        if conn:
            cur.close()
            conn.close()


if __name__ == "__main__":
    populate_airplanes()
