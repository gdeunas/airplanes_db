class DataProcessor:
    @staticmethod
    def process_country_data(name: str, latitude: float, longitude: float) -> tuple:
        """Обрабатывает данные страны перед сохранением в БД"""
        if latitude is None or longitude is None:
            # Логика обработки отсутствующих координат
            latitude, longitude = 0.0, 0.0
        return (name, latitude, longitude)

    @staticmethod
    def process_airplane_data(raw_data: list) -> list:
        """Обрабатывает сырые данные самолётов"""
        processed = []
        for airplane in raw_data:
            if len(airplane) >= 10:
                processed.append(
                    {
                        "icao24": airplane[0],
                        "callsign": airplane[1],
                        "origin_country": airplane[2],
                        "latitude": airplane[6],
                        "longitude": airplane[5],
                        "altitude": airplane[7],
                        "velocity": airplane[9],
                    }
                )
        return processed
