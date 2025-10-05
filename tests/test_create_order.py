import requests
import allure

from tests.helpers import BASE_URL


@allure.suite("Orders")
@allure.feature("Create order")
class TestCreateOrder:

    @allure.story("Authorized")
    @allure.title("Создать заказ с ингредиентами (авторизован)")
    def test_create_order_authorized_with_ingredients_success(self, user, ingredients_ids):
        payload = {"ingredients": ingredients_ids[:2]}
        resp = requests.post(
            f"{BASE_URL}/orders",
            json=payload,
            headers={"Authorization": user["accessToken"]},
        )
        body = resp.json()
        assert resp.status_code == 200 and body.get("success") is True and body.get("order", {}).get("number") is not None

    @allure.story("Unauthorized")
    @allure.title("Создать заказ с ингредиентами (без авторизации)")
    def test_create_order_unauthorized_with_ingredients_unauthorized(self, ingredients_ids):
        payload = {"ingredients": ingredients_ids[:2]}
        resp = requests.post(f"{BASE_URL}/orders", json=payload)
        body = resp.json()
        assert resp.status_code == 200 and body.get("success") is True and body.get("order", {}).get(
            "number") is not None   # тут такое поведение системы, что можно сделать заказ без авторизации

    @allure.story("Authorized")
    @allure.title("Создать заказ без ингредиентов (авторизован)")
    def test_create_order_authorized_without_ingredients_bad_request(self, user):
        payload = {"ingredients": []}
        resp = requests.post(
            f"{BASE_URL}/orders",
            json=payload,
            headers={"Authorization": user["accessToken"]},
        )
        body = resp.json()
        assert resp.status_code == 400 and body.get("success") is False and body.get("message") == "Ingredient ids must be provided"

    @allure.story("Authorized")
    @allure.title("Создать заказ с неверным хешем ингредиентов (авторизован)")
    def test_create_order_authorized_with_invalid_hash_internal_error(self, user):
        payload = {"ingredients": ["not-a-valid-id"]}
        resp = requests.post(
            f"{BASE_URL}/orders",
            json=payload,
            headers={"Authorization": user["accessToken"]},
        )
        assert resp.status_code == 500
