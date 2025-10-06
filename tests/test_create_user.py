import pytest
import requests
from helpers import unique_email, generate_random_string
import allure

from urls import URL_AUTH_REGISTER, URL_AUTH_USER


@allure.suite("Auth")
@allure.feature("User registration")
class TestCreateUser:
    @allure.story("Create unique user")
    @allure.title("Создать уникального пользователя → 200, success=true")
    def test_register_unique_user_success(self):
        with allure.step("Подготовить уникальные данные пользователя"):
            payload = {
                "email": unique_email(),
                "password": generate_random_string(10),
                "name": generate_random_string(8).title()
            }
        with allure.step("Проверить успешную регистрацию"):
            resp = requests.post(URL_AUTH_REGISTER, data=payload)
            assert resp.status_code == 200
            assert resp.json().get("success") is True

        with allure.step("Удаления созданных после теста данных"):
            access_token = resp.json().get("accessToken")
            resp_del = requests.delete(URL_AUTH_USER, headers={"Authorization": access_token})
            assert resp_del.status_code == 202

    def test_register_existing_user_forbidden(self, user):
        payload = {"email": user["email"], "password": user["password"], "name": user["name"]}

        with allure.step("Выполнить POST /auth/register повторно"):
            resp = requests.post(URL_AUTH_REGISTER, json=payload)
            body = resp.json()

        with allure.step("Проверить 403 и сообщение 'User already exists'"):
            assert resp.status_code == 403 and body.get("success") is False and body.get("message") == "User already exists"

    @pytest.mark.parametrize("missing_key", ["email", "password", "name"])
    @allure.story("Create user with missing field")
    @allure.title("Регистрация без обязательного поля: {missing_key} → 403")
    def test_register_missing_required_field_forbidden(self, missing_key):
        with allure.step(f"Подготовить данные без поля '{missing_key}'"):
            payload = {"email": unique_email(), "password": "P@ssw0rd!", "name": "Auto User"}
            payload.pop(missing_key)

        with allure.step("Выполнить POST /auth/register"):
            resp = requests.post(URL_AUTH_REGISTER, json=payload)
            body = resp.json()

        with allure.step("Проверить 403 и сообщение о обязательных полях"):
            assert resp.status_code == 403 and body.get("success") is False and body.get(
                "message") == "Email, password and name are required fields"
