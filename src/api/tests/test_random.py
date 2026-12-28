import allure

from src.api.clients.random import get_random_character
from src.api.helpers.api_client import get_client


@allure.epic("Сервис Случайные данные [Random]")
@allure.feature("Получение случайных данных")
class TestRandom:

    client = get_client(timeout=30)

    @allure.story("Получение информации о случайном персонаже")
    @allure.title("Получение случайного персонажа")
    @allure.tag("API")
    def test_get_random_characters(self):
        """Получение случайного персонажа"""

        with allure.step("Отправим GET-запрос на получение случайного персонажа"):
            response = get_random_character(self.client)

        with allure.step("Проверим, что статус ответа 200"):
            assert response.status_code == 200