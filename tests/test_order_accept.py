import copy

import allure
import requests

from config import BASE_URL
from data.order_data import ORDER_PAYLOAD


def create_order_and_get_id():
    response = requests.post(f'{BASE_URL}/api/v1/orders', json=ORDER_PAYLOAD)
    assert response.status_code == 201
    track = response.json()['track']
    track_response = requests.get(f'{BASE_URL}/api/v1/orders/track', params={'t': track})
    assert track_response.status_code == 200
    return track_response.json()['order']['id']


class TestOrderAccept:

    @allure.title('Успешное принятие заказа возвращает ok:true')
    def test_accept_order_success(self, courier_id):
        order_id = create_order_and_get_id()

        response = requests.put(
            f'{BASE_URL}/api/v1/orders/accept/{order_id}',
            params={'courierId': courier_id},
        )

        assert response.status_code == 200
        assert response.json() == {'ok': True}

    @allure.title('Ошибка при принятии заказа без id курьера')
    def test_accept_order_without_courier_id(self):
        order_id = create_order_and_get_id()

        response = requests.put(f'{BASE_URL}/api/v1/orders/accept/{order_id}')

        assert response.status_code == 400
        assert response.json()['message'] == 'Недостаточно данных для поиска'

    @allure.title('Ошибка при принятии заказа с неверным id курьера')
    def test_accept_order_with_invalid_courier_id(self):
        order_id = create_order_and_get_id()

        response = requests.put(
            f'{BASE_URL}/api/v1/orders/accept/{order_id}',
            params={'courierId': 999999999},
        )

        assert response.status_code == 404
        assert response.json()['message'] == 'Курьера с таким id не существует'

    @allure.title('Ошибка при принятии заказа с неверным id заказа')
    def test_accept_order_with_invalid_order_id(self, courier_id):
        response = requests.put(
            f'{BASE_URL}/api/v1/orders/accept/999999999',
            params={'courierId': courier_id},
        )

        assert response.status_code == 404
        assert response.json()['message'] == 'Заказа с таким id не существует'
