import pytest
import requests
from tests.services.users import register_new_user_and_return_login_password
from urls import URL_INGREDIENTS, URL_AUTH_USER


@pytest.fixture
def user():
    # Создает пользователя перед тестом и удаляет его после теста
    creds = register_new_user_and_return_login_password()
    email, password, name, access, refresh = creds

    yield {
        "email": email,
        "password": password,
        "name": name,
        "accessToken": access,
        "refreshToken": refresh,
    }

    # teardown: удаляем пользователя по accessToken
    requests.delete(URL_AUTH_USER, headers={"Authorization": access})


@pytest.fixture
def ingredients_ids():
    # Возврат корректных ингред., для сбора заказа
    resp = requests.get(URL_INGREDIENTS)
    body = resp.json()
    items = body.get("data") or body.get("ingredients") or []
    ids = [i.get("_id") or i.get("id") for i in items if (i.get("_id") or i.get("id"))]
    return ids
