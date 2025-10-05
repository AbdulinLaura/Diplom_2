import allure
import pytest
import requests
from tests.helpers import BASE_URL, unique_email, generate_random_string


class TestUserLogin:
    @allure.story("Login with existing user")
    @allure.title("Логин под существующим пользователем")
    def test_login_existing_user_success(self, user):
        with allure.step("Подготовить корректные учётные данные"):
            payload = {"email": user["email"], "password": user["password"]}
            resp = requests.post(f"{BASE_URL}/auth/login", json=payload)
            body = resp.json()
            assert resp.status_code == 200 and body.get(
                "success") is True and "accessToken" in body and "refreshToken" in body

    @pytest.mark.parametrize(
        "override",
        [
            {"email": unique_email()},  # неверная почта
            {"password": generate_random_string(8)}  # неверный пароль
        ],
        ids=["wrong_email", "wrong_password"],
    )
    @allure.title("Ошибка при неверном email или пароле")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_returns_error_when_email_or_password_is_wrong(self, override, user):
        payload = {"email": user["email"], "password": user["password"]}
        payload.update(override)

        resp = requests.post(f"{BASE_URL}/auth/login", json=payload)
        body = resp.json()

        assert (
                resp.status_code == 401
                and body.get("success") is False
                and body.get("message") == "email or password are incorrect"
        )


