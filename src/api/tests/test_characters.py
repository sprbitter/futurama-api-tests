import os
from pathlib import Path
from urllib.parse import urlparse

import allure
import pytest

from src.api.clients.characters import get_characters_id, get_characters
from src.api.helpers.api_client import get_client
from src.api.helpers.downloads import download_file

@allure.epic("Сервис Персонажи [Characters]")
@allure.feature("Получение информации о персонаже")
class TestCharacters:
    client = get_client()

    @allure.story("Получение информации о персонаже по ИД")
    @allure.tag("API")
    @allure.testcase(url="https://www.hello-world.com/")
    @pytest.mark.parametrize("character_id, character_name", [(1, "Philip J. Fry"),
                                         (16, "Bender Bending Rodríguez"),
                                         (425, "Turanga Leela")], )
    def test_get_characters_by_id(
            self,
            character_id,
            character_name, ):
        """Проверка получения информации о персонаже по ИД."""

        with allure.step(f"Получение информации о пользователе с ИД {character_id}"):
            model_data = get_characters_id(self.client, character_id)
        with allure.step(f"Проверим что полученое имя пользователя равно {character_name}"):
            assert model_data.name.root == character_name

    @allure.story("Попытка получить информацию по несуществующему ИД")
    def test_negative_get_character_by_id(self):
        """Негативная проверка получения информации о персонаже по ИД."""

        response = get_characters_id(self.client, 0, valid_status=404)
        assert response.status_code == 404
        assert response.json()["detail"] == "Character not found"

    @allure.story("Получение списка персонажей")
    def test_get_character(self):
        """Проверка получение списка персонажей."""

        response = get_characters(self.client)
        assert response.status_code == 200
        assert len(response.json()["items"]) == 50

    @allure.story("Получение изображений персонажей")
    @allure.title("Загрузка изображения")
    def test_download_image(self):
        """Загрузка изображения."""
        model_data = get_characters_id(self.client, 1)
        image_url = str(model_data.image)
        filename = Path(urlparse(image_url).path).name
        image_response = self.client.get(image_url)
        image_content = image_response.content

        file_path = download_file(filename, image_content)

        assert os.path.exists(file_path), "Файл не был сохранен"

    @allure.story("Демонстрация ошибки в отчете allure. Попытка получить информацию по несуществующему ИД")
    @allure.issue(url="https://www.hello-world.com/", name="Ссылка на баг")
    @pytest.mark.xfail(reason="Демонстрационное падение", strict=True)
    def test_broken_get_character_by_id(self):
        """Сломаная проверка. Демонстрация ошибки в отчете allure.
        Негативная проверка получения информации о персонаже по ИД."""
        with allure.step("Получим информацию по ИД"):
            response = get_characters_id(self.client, 0, valid_status=404)
        assert response.status_code == 404
        assert response.json()["detail"] == "Character not not found"
