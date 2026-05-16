import random
import string

import requests

from config import BASE_URL


def generate_random_string(length):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def register_new_courier_and_return_login_password():
    login_pass = []

    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    payload = {
        'login': login,
        'password': password,
        'firstName': first_name,
    }

    response = requests.post(f'{BASE_URL}/api/v1/courier', json=payload)

    if response.status_code == 201:
        login_pass.append(login)
        login_pass.append(password)
        login_pass.append(first_name)

    return login_pass


def delete_courier_by_login_password(login, password):
    response = requests.post(
        f'{BASE_URL}/api/v1/courier/login',
        json={'login': login, 'password': password},
    )
    if response.status_code == 200:
        courier_id = response.json()['id']
        requests.delete(f'{BASE_URL}/api/v1/courier/{courier_id}')
