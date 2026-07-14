import allure
import requests
from urls import BASE_URL
from utils import generate_email, generate_password

@allure.step('Генерируем набор данных для тестового пользователя')
def generate_new_user_data():
    email = generate_email()
    password = generate_password()

    payload = {
        "email": email,
        "password": password,
        "submitPassword": password
    }

    return payload

@allure.step('Создаём тестового пользователя и возвращаем его данные')
def register_user_and_return_user_data():
    user_data = {}
    payload = generate_new_user_data()

    register_user_response = send_register_user_request(payload)

    user_data['email'] = payload['email']
    user_data['password'] = payload['password']
    user_data['submitPassword'] = payload['submitPassword']
    user_data['access_token'] = register_user_response.json()['access_token']['access_token']
    user_data['id'] = register_user_response.json()['user']['id']

    return user_data

@allure.step('Отправляем запрос на создание пользователя и возвращаем ответ')
def send_register_user_request(payload):
    headers = {
        'Content-Type': 'application/json'
    }
    response = requests.post(f'{BASE_URL}api/signup', json=payload, headers=headers)

    return response

@allure.step('Отправляем запрос на авторизацию пользователя и возвращаем ответ')
def send_singin_user_request(payload):
    headers = {
        'Content-Type': 'application/json'
    }
    response = requests.post(f'{BASE_URL}/api/signin', json=payload, headers=headers)

    return response

@allure.step('Отправляем запрос на создание заказа и возвращаем ответ')
def send_create_order_request(payload, token):
    headers = {
        'Authorization': f'Bearer {token}'
    }
    
    multipart_payload = {key: (None, str(value)) for key, value in payload.items()}
    response = requests.post(f'{BASE_URL}/api/create-listing', files=multipart_payload, headers=headers)

    return response

@allure.step('Отправляем запрос на редактирование заказа и возвращаем ответ')
def send_edit_order_request(payload, token, order_id):
    headers = {
        'Authorization': f'Bearer {token}'
    }
    
    multipart_payload = {key: (None, str(value)) for key, value in payload.items()}
    response = requests.patch(f'{BASE_URL}/api/update-offer/{order_id}', files=multipart_payload, headers=headers)

    return response

@allure.step('Отправляем запрос на удаление заказа и возвращаем ответ')
def send_delete_order_request(token, order_id):
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {token}'
    }
    
    response = requests.delete(f'{BASE_URL}/api/listings/{order_id}', headers=headers)

    return response
