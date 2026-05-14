import requests


class APIClient:
    """Клиент для работы с внешними API"""

    @staticmethod
    def get_country_coordinates(country_name: str) -> tuple:
        """Получает координаты страны через Nominatim API

        Args:
            country_name (str): Название страны

        Returns:
            tuple: (широта, долгота) или (None, None) при ошибке
        """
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

    @staticmethod
    def get_airplanes_data() -> list:
        """Получает данные о самолётах через Opensky API

        Returns:
            list: Список данных о самолётах
        """
        url = "https://opensky-network.org/api/states/all"
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            return data.get("states", []) if data else []
        except requests.RequestException:
            return []
