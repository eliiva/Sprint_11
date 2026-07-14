import pytest
from helpers import register_user_and_return_user_data, send_delete_order_request

@pytest.fixture(scope="function")
def registered_user():
    user_data = register_user_and_return_user_data()
    
    yield user_data

@pytest.fixture(scope="function")
def orders_for_delete(registered_user):
    token = registered_user['access_token']
    order_ids = []
    
    yield order_ids

    for order_id in order_ids:
        try:
            send_delete_order_request(token, order_id)
        except Exception as e:
            print(f"Не удалось удалить заказ {order_id}: {e}")
