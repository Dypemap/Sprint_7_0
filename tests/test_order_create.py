import copy

import allure
import pytest
import requests

from config import BASE_URL
from data.order_data import ORDER_PAYLOAD


class TestOrderCreate:

    @pytest.mark.parametrize(
        'color',
        [
            ['BLACK'],
            ['GREY'],
            ['BLACK', 'GREY'],
            None,
        ],
    )
    @allure.title('Создание заказа с разными вариантами цвета')
    def test_create_order_with_color_options(self, color):
        payload = copy.deepcopy(ORDER_PAYLOAD)
        if color is not None:
            payload['color'] = color

        response = requests.post(f'{BASE_URL}/api/v1/orders', json=payload)

        assert response.status_code == 201
        assert 'track' in response.json()
