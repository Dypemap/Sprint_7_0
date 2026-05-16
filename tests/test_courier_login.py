import allure
import pytest
import requests

from config import BASE_URL
from helpers.courier_helper import generate_random_string


class TestCourierLogin:

    @allure.title('Курьер может авторизоваться')
    def test_courier_can_login(self, courier_credentials):
        login, password = courier_credentials[0], courier_credentials[1]

        response = requests.post(
            f'{BASE_URL}/api/v1/courier/login',
            json={'login': login, 'password': password},
        )

        assert response.status_code == 200
        assert 'id' in response.json()

    @allure.title('Ошибка при неверном логине или пароле')
    def test_login_with_wrong_credentials(self, courier_credentials):
        login = courier_credentials[0]

        response = requests.post(
            f'{BASE_URL}/api/v1/courier/login',
            json={'login': login, 'password': 'wrong_password'},
        )

        assert response.status_code == 404
        assert response.json()['message'] == 'Учетная запись не найдена'

    @allure.title('Ошибка при авторизации несуществующего курьера')
    def test_login_nonexistent_courier(self):
        response = requests.post(
            f'{BASE_URL}/api/v1/courier/login',
            json={
                'login': generate_random_string(10),
                'password': generate_random_string(10),
            },
        )

        assert response.status_code == 404
        assert response.json()['message'] == 'Учетная запись не найдена'

    @pytest.mark.parametrize('empty_field', ['login', 'password'])
    @allure.title('Ошибка при авторизации без логина или пароля')
    def test_login_without_required_field(self, courier_credentials, empty_field):
        payload = {
            'login': courier_credentials[0],
            'password': courier_credentials[1],
        }
        payload[empty_field] = ''

        response = requests.post(
            f'{BASE_URL}/api/v1/courier/login',
            json=payload,
        )

        assert response.status_code == 400
        assert response.json()['message'] == 'Недостаточно данных для входа'
