import os

from dotenv import load_dotenv

from src.create_tables import create_tables
from src.db_manager import DBManager

load_dotenv()


def main():
    """Основная функция для выполнения операций с базой данных."""
    try:
        print("Создание таблиц базы данных...")
        create_tables()
        print("Таблицы успешно созданы.")

        host = os.environ.get("HOST")
        database = os.environ.get("DATABASE")
        user = os.environ.get("USER")
        password = os.environ.get("PASSWORD")

        print(f"Подключение к БД: {user}@{host}/{database}")

        db_manager = DBManager(
            host=host, database=database, user=user, password=password
        )

        print("Получение количества стран и самолётов...")
        result = db_manager.get_countries_and_aeroplanes_count()

        if isinstance(result, (list, tuple)) and len(result) >= 2:
            countries_count, airplanes_count = result[0], result[1]
            print(f"Количество стран: {countries_count}")
            print(f"Количество самолётов: {airplanes_count}")
        else:
            print(
                f"Ошибка: метод get_countries_and_aeroplanes_count вернул некорректный результат: {result}"
            )
            raise ValueError("Метод должен возвращать минимум два значения")

        print("Получение данных обо всех самолётах...")
        all_airplanes = db_manager.get_all_aeroplanes()
        print(f"Всего получено {len(all_airplanes)} самолётов:")
        if all_airplanes:
            for plane in all_airplanes[:5]:
                print(
                    f"  - ID: {plane['id']}, Callsign: {plane['callsign']}, "
                    f"Country: {plane['origin_country']}, Speed: {plane['velocity']} km/h"
                )
        else:
            print("  - Данные отсутствуют")

        print("Расчёт средней скорости самолётов...")
        avg_speed = db_manager.get_avg_speed()
        if avg_speed is not None:
            print(f"Средняя скорость самолётов: {avg_speed:.2f} км/ч")
        else:
            print("Средняя скорость не может быть рассчитана (нет данных)")

        print("Поиск самолётов со скоростью выше средней...")
        fast_planes = db_manager.get_aeroplanes_with_higher_speed()
        print(f"Самолётов со скоростью выше средней: {len(fast_planes)}")
        if fast_planes:
            for plane in fast_planes[:5]:
                print(
                    f"  - ID: {plane['id']}, Callsign: {plane['callsign']}, "
                    f"Speed: {plane['velocity']} km/h, Country: {plane['origin_country']}"
                )
        else:
            print("  - Самолётов с высокой скоростью не найдено")

        print("Поиск самолётов по ключевому слову...")
        keyword = "UAL"
        keyword_planes = db_manager.get_aeroplanes_with_keyword(keyword)
        print(f"Самолётов с ключевым словом '{keyword}': {len(keyword_planes)}")
        if keyword_planes:
            for plane in keyword_planes[:5]:
                print(
                    f"  - ID: {plane['id']}, Callsign: {plane['callsign']}, "
                    f"Country: {plane['origin_country']}, Speed: {plane['velocity']} km/h"
                )
        else:
            print("  - Самолётов с ключевым словом не найдено")

    except Exception as e:
        print(f"Произошла ошибка при выполнении операций с БД: {e}")
        raise


if __name__ == "__main__":
    main()
