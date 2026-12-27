import requests
import pytest
import allure

from urls import CREATE_ORDER_URL
from helpers.helpers_order import generate_order_data


class TestCreateOrder:

    @allure.title('Проверка создания заказа с разными цветами')
    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        None
    ])
    def test_create_order_success(self, color):
        payload = generate_order_data()

        if color is not None:
            payload["color"] = color

        response = requests.post(
            CREATE_ORDER_URL,
            json=payload
        )

        assert response.status_code == 201
        assert "track" in response.json()
        assert isinstance(response.json()["track"], int)