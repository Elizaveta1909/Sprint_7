import requests
import random
import string
import allure

from urls import CREATE_COURIER_URL

def generate_random_string(length):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

@allure.step('Генерируем данные курьера')
def generate_courier_data():
    return {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10)
    }

@allure.step('Регистрация курьера')
def register_new_courier():
    payload = generate_courier_data()

    response = requests.post(
        CREATE_COURIER_URL,
        json=payload
    )

    assert response.status_code == 201, response.text

    return payload

@allure.step('Успешный вход курьера')
def courier_login_success():
    courier = register_new_courier()

    return {
        "login": courier["login"],
        "password": courier["password"]
    }


@allure.step('Вход курьера без логина')
def courier_login_no_login():
    payload = courier_login_success()
    del payload["login"]

    return payload


@allure.step('Вход курьера без пароля')
def courier_login_no_password():
    payload = courier_login_success()
    del payload["password"]

    return payload


@allure.step('Вход курьера с неверным логином')
def courier_login_wrong_login():
    payload = courier_login_success()
    payload["login"] = payload["login"] + "_wrong"

    return payload


@allure.step('Вход курьера с неверным паролем')
def courier_login_wrong_password():
    payload = courier_login_success()
    payload["password"] = payload["password"] + "_wrong"

    return payload


@allure.step('Вход курьера с несуществующим логином')
def courier_login_nonexistent():
    return {
        "login": generate_random_string(10),
        "password": generate_random_string(10)
    }