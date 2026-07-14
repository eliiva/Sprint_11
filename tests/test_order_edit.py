import allure
from helpers import send_create_order_request, send_edit_order_request, register_user_and_return_user_data
from data import CREATE_ORDER_PAYLOAD, EDIT_ORDER_PAYLOAD
from errors import WRONG_AUTHORIZATION_CODE_ERROR, WRONG_AUTHORIZATION_CODE_MESSAGE

class TestOrderEdit:
      
    @allure.title('Успешное редактирование объявления')
    def test_edit_order_success(self, registered_user, orders_for_delete):
        token = registered_user['access_token'] 

        create_response = send_create_order_request(CREATE_ORDER_PAYLOAD, token)
        created_order_id = create_response.json()['id']
        orders_for_delete.append(created_order_id)
        created_at = create_response.json()['createdAt']

        edit_response = send_edit_order_request(EDIT_ORDER_PAYLOAD, token, created_order_id)
        edit_order_data = edit_response.json()

        assert edit_response.status_code == 200
        assert 'id' in edit_order_data
        assert edit_order_data['id'] == created_order_id
        assert 'name' in edit_order_data
        assert edit_order_data['name'] == EDIT_ORDER_PAYLOAD['name']
        assert 'category' in edit_order_data
        assert edit_order_data['category'] == EDIT_ORDER_PAYLOAD['category']
        assert 'condition' in edit_order_data
        assert edit_order_data['condition'] == EDIT_ORDER_PAYLOAD['condition']
        assert 'city' in edit_order_data
        assert edit_order_data['city'] == EDIT_ORDER_PAYLOAD['city']
        assert 'description' in edit_order_data
        assert edit_order_data['description'] == EDIT_ORDER_PAYLOAD['description']
        assert 'price' in edit_order_data
        assert edit_order_data['price'] == EDIT_ORDER_PAYLOAD['price']
        assert 'owner' in edit_order_data
        assert edit_order_data['owner'] == registered_user['id'] 
        assert 'updatedAt' in edit_order_data
        assert 'createdAt' in edit_order_data
        assert edit_order_data['createdAt'] == created_at
        assert edit_order_data['img1'] is None
        assert edit_order_data['img2'] is None
        assert edit_order_data['img3'] is None
        assert edit_order_data['isFavorite'] is None


    @allure.title('Неуспешное редактирование объявления с токеном другого другого пользователя')
    def test_edit_order_other_user_token_failed(self, registered_user):
        first_user_token = registered_user['access_token'] 
        create_response = send_create_order_request(CREATE_ORDER_PAYLOAD, first_user_token)
        create_order_id = create_response.json()['id']

        second_user_data = register_user_and_return_user_data()
        second_user_token = second_user_data['access_token']
        edit_response = send_edit_order_request(EDIT_ORDER_PAYLOAD, second_user_token, create_order_id)
        edit_order_data = edit_response.json()

        assert edit_response.status_code == 401
        assert edit_order_data['error'] == WRONG_AUTHORIZATION_CODE_ERROR
        assert edit_order_data['message'] == WRONG_AUTHORIZATION_CODE_MESSAGE
