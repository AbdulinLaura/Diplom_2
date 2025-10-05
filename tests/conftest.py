import pytest
import requests
from tests.helpers import BASE_URL, register_new_user_and_return_login_password


@pytest.fixture
def user():
    # Создает пользователя перед тестом и удаляет его после теста
    creds = register_new_user_and_return_login_password()
    assert creds, "Не удалось создать пользователя с помощью helpers"
    email, password, name, access, refresh = creds

    yield {
        "email": email,
        "password": password,
        "name": name,
        "accessToken": access,
        "refreshToken": refresh,
    }

    # teardown: удаляем пользователя по accessToken
    requests.delete(f"{BASE_URL}/api/auth/user", headers={"Authorization": access})


@pytest.fixture
def ingredients_ids():
    # Возврат корректных ингред., для сбора заказа
    resp = requests.get(f"{BASE_URL}/ingredients")
    assert resp.status_code == 200, f"GET /ingredients упал: {resp.status_code} {resp.text}"
    body = resp.json()
    items = body.get("data") or body.get("ingredients") or []
    ids = [i.get("_id") or i.get("id") for i in items if (i.get("_id") or i.get("id"))]
    assert ids, "Не получили id ингредиентов"
    return ids
