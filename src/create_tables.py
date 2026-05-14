import os

import psycopg2
from dotenv import load_dotenv

load_dotenv()


def create_tables():
    conn = None
    cur = None

    try:
        db_params = {
            "host": os.getenv("HOST"),
            "database": os.getenv("DATABASE"),
            "user": os.getenv("USER"),
            "password": os.getenv("PASSWORD"),
            "port": int(os.getenv("PORT")),
        }

        conn = psycopg2.connect(**db_params)
        cur = conn.cursor()

        create_countries_table = """
        CREATE TABLE IF NOT EXISTS countries (
            id SERIAL PRIMARY KEY,
            name VARCHAR(255) NOT NULL UNIQUE,
            latitude DECIMAL(10, 6),
            longitude DECIMAL(10, 6)
        );
        """
        cur.execute(create_countries_table)

        create_airplanes_table = """
        CREATE TABLE IF NOT EXISTS airplanes (
            id SERIAL PRIMARY KEY,
            icao24 VARCHAR(8) UNIQUE,
            callsign VARCHAR(20),
            origin_country VARCHAR(255),
            latitude DECIMAL(10, 6),
            longitude DECIMAL(10, 6),
            altitude DECIMAL(10, 2),
            velocity DECIMAL(8, 2),
            country_id INTEGER REFERENCES countries(id),
            last_seen TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """
        cur.execute(create_airplanes_table)

        conn.commit()
        # print("Таблицы успешно созданы!")

    # except psycopg2.OperationalError as e:
    #    print(f"Ошибка подключения к БД: {e}")
    except Exception as e:
        print(f"Другая ошибка: {e}")
        if conn:
            conn.rollback()
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


if __name__ == "__main__":
    create_tables()
