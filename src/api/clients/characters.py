import allure

from src.api.models.api_models import GetCharacterResponse

sufix_url = "api/characters"


def get_characters_id(client, character_id, valid_status=None):
    """Получение информации о персонаже по его идентификатору.

    :param client: Экземпляр HTTP-клиента для выполнения запроса.
    :param character_id: Уникальный идентификатор персонажа.
    :param valid_status: Ожидаемый статус-код для негативных проверок (если указан, возвращается сырой объект ответа).
    :return: Валидированная модель персонажа GetCharacterResponse или сырой объект Response.
    """
    with allure.step(f"Отправим GET-запросе на URL {sufix_url}/{character_id}"):
        response = client.get(f"{sufix_url}/{character_id}")
    if valid_status:
        return response
    assert response.status_code == 200
    return GetCharacterResponse.model_validate(response.json())


def get_characters(client, order_by: str = "id", order_by_direction: str = "asc", page: int = 1, size: int = 50,
                   gender: str | None = None, species: str | None = None):
    """Получение списка персонажей с возможностью фильтрации и сортировки.

    :param client: Экземпляр HTTP-клиента для выполнения запроса.
    :param order_by: Поле для сортировки результатов (по умолчанию "id").
    :param order_by_direction: Направление сортировки: "asc" или "desc" (по умолчанию "asc").
    :param page: Номер страницы пагинации (по умолчанию 1).
    :param size: Количество элементов на странице (по умолчанию 50).
    :param gender: Фильтр по полу персонажа (опционально).
    :param species: Фильтр по виду/расе персонажа (опционально).
    :return: Объект ответа от сервера со списком персонажей.
    """
    params = {
        "orderBy": order_by,
        "orderByDirection": order_by_direction,
        "page": page,
        "size": size,
    }
    if gender:
        params["gender"] = gender
    if species:
        params["species"] = species

    return client.get(sufix_url, params=params)
