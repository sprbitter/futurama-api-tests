import allure

from src.api.clients.random import get_random_character
from src.api.helpers.api_client import get_client

class TestRandom:

    client = get_client(timeout=30)

    @allure.story("Получение информации о случайном персонаже")
    @allure.tag("API")
    def test_get_random_characters(self):
        """Получение случаного персонажа"""

        response = get_random_character(self.client)
        assert response.status_code == 200