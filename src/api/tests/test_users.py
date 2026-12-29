import allure

from src.api.clients.users import post_users, get_users, put_users, get_users_me
from src.api.helpers.fakers import fake


@allure.epic("Сервис Пользователи [Users]")
@allure.feature("Управление пользователями")
class TestUsers:

    @allure.story("Создание пользователя")
    @allure.title("Регистрация нового пользователя")
    @allure.tag("API")
    def test_create_user(self, auth_client, new_user_data):
        """Проверка создания пользователя."""

        username = new_user_data["username"]

        with allure.step(f"Отправим POST-запрос на создание пользователя {username}"):
            response = post_users(auth_client, **new_user_data)

        with allure.step("Проверим, что статус ответа 201"):
            assert response.status_code == 201

        with allure.step(f"Найдём пользователя {username} в списке"):
            user_response = get_users(auth_client, username=username)
            assert next((user for user in user_response.json()["items"] if user["username"]
                         == username), None), f"Пользователь {username} не был создан"

    @allure.story("Редактирование профиля")
    @allure.title("Изменение имени, фамилии и отчества")
    @allure.tag("API")
    def test_change_user(self, auth_client, profile_data):
        """Изменяет информацию о пользователе"""


        with allure.step("Отправим PUT-запрос на изменение профиля"):
            change_response = put_users(auth_client, **profile_data)

        with allure.step("Проверим, что статус ответа 200"):
            assert change_response.status_code == 200

        with allure.step("Получим профиль текущего пользователя"):
            user_info = get_users_me(auth_client)

        with allure.step("Проверим, что данные профиля обновились"):
            assert user_info.json()["name"] == profile_data["name"]
            assert user_info.json()["surname"] == profile_data["surname"]
            assert user_info.json()["middleName"] == profile_data["middlename"]
