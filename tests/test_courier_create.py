import allure
import pytest
import requests

from config import BASE_URL
from helpers.courier_helper import (
    delete_courier_by_login_password,
    generate_random_string,
    register_new_courier_and_return_login_password,
)


class TestCourierCreate:

    @allure.title('Курьера можно создать')
    def test_create_courier_success(self):
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        payload = {'login': login, 'password': password, 'firstName': first_name}

        response = requests.post(f'{BASE_URL}/api/v1/courier', json=payload)

        try:
            assert response.status_code == 201
            assert response.json() == {'ok': True}
        finally:
            delete_courier_by_login_password(login, password)

    @allure.title('Нельзя создать двух одинаковых курьеров')
    def test_cannot_create_duplicate_courier(self):
        login_pass = register_new_courier_and_return_login_password()
        assert login_pass
        payload = {
            'login': login_pass[0],
            'password': login_pass[1],
            'firstName': login_pass[2],
        }
        try:
            duplicate_response = requests.post(
                f'{BASE_URL}/api/v1/courier',
                json=payload,
            )
            assert duplicate_response.status_code == 409
            assert duplicate_response.json()['message'] == (
                'Этот логин уже используется. Попробуйте другой.'
            )
        finally:
            delete_courier_by_login_password(login_pass[0], login_pass[1])

    @pytest.mark.parametrize('missing_field', ['login', 'password'])
    @allure.title('Нельзя создать курьера без обязательного поля')
    def test_create_courier_without_required_field(self, missing_field):
        payload = {
            'login': generate_random_string(10),
            'password': generate_random_string(10),
            'firstName': generate_random_string(10),
        }
        del payload[missing_field]

        response = requests.post(f'{BASE_URL}/api/v1/courier', json=payload)

        assert response.status_code == 400
        assert response.json()['message'] == (
            'Недостаточно данных для создания учетной записи'
        )
