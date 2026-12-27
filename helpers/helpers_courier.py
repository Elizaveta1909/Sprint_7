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

@allure.step('Регистрация курьера. Позитивный тест.')
def register_new_courier():
    payload = generate_courier_data()

    response = requests.post(
        CREATE_COURIER_URL,
        json=payload
    )

    assert response.status_code == 201, response.text

    return payload

@allure.step('Регистрация курьера без логина. Негативный тест') 
def generate_courier_no_login():
    return {
        "password": generate_random_string(10),
        "firstName": generate_random_string(10)
    }

@allure.step('Регистрация курьера без пароля. Негативный тест')    
def generate_courier_no_password():
    return {
        "login": generate_random_string(10),
        "firstName": generate_random_string(10)
    }



