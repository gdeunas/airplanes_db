import psycopg2
from dotenv import load_dotenv
from psycopg2.extras import RealDictCursor

load_dotenv()


class DBManager:
    """Менеджер для работы с базой данных PostgreSQL"""

    def __init__(
        self, host: str, database: str, user: str, password: str, port: int = 5432
    ):
        """Инициализация соединения с БД

        Args:
            host (str): Хост БД
            database (str): Имя базы данных
            user (str): Пользователь БД
            password (str): Пароль БД
            port (int): Порт БД (по умолчанию 5432)
        """
        self.connection = psycopg2.connect(
            host=host, database=database, user=user, password=password, port=port
        )

    def get_countries_and_aeroplanes_count(self) -> list:
        """Получает список всех стран и количество самолётов в их воздушных пространствах

        Returns:
            list: Список словарей с полями 'name' и 'airplane_count'
        """
        query = """
        SELECT c.name, COUNT(a.id) as airplane_count
        FROM countries c
        LEFT JOIN airplanes a ON c.id = a.country_id
        GROUP BY c.name
        ORDER BY airplane_count DESC
        """
        with self.connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(query)
            return cursor.fetchall()

    def get_all_aeroplanes(self) -> list:
        """Получает список всех воздушных судов

        Returns:
            list: Список словарей с данными о самолётах
        """
        query = "SELECT * FROM airplanes ORDER BY last_seen DESC"
        with self.connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(query)
            return cursor.fetchall()

    def get_avg_speed(self) -> float:
        """Получает среднюю скорость по самолётам

        Returns:
            float: Средняя скорость в км/ч
        """
        query = "SELECT COALESCE(AVG(velocity), 0) as avg_speed FROM airplanes"
        with self.connection.cursor() as cursor:
            cursor.execute(query)
            result = cursor.fetchone()
            return float(result[0]) if result else 0.0

    def get_aeroplanes_with_higher_speed(self) -> list:
        """Получает список самолётов со скоростью выше средней

        Returns:
            list: Список словарей с данными самолётов
        """
        avg_speed = self.get_avg_speed()
        query = "SELECT * FROM airplanes WHERE velocity > %s ORDER BY velocity DESC"
        with self.connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(query, (avg_speed,))
            return cursor.fetchall()

    def get_aeroplanes_with_keyword(self, keyword: str) -> list:
        """Получает список самолётов, в позывном которых есть ключевые символы

        Args:
            keyword (str): Ключевое слово для поиска

        Returns:
            list: Список словарей с данными самолётов
        """
        query = "SELECT * FROM airplanes WHERE callsign ILIKE %s ORDER BY callsign"
        with self.connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(query, (f"%{keyword}%",))
            return cursor.fetchall()

    def close(self):
        """Закрывает соединение с БД"""
        if self.connection:
            self.connection.close()
