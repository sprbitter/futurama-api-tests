suffix_url = "api/random"

def get_random_character(client):
    """Получение информации о случайном персонаже.

    :param client: Экземпляр HTTP-клиента для выполнения запроса.
    :return: Объект ответа от сервера с данными случайного персонажа.
    """
    return client.get(f"{suffix_url}/character")
