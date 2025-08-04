import random
from utils.helpers import wait_for_order

def test_place_and_get_order(api):
    order_id = random.randint(10000, 99999)
    order_body = {
        "id": order_id,
        "petId": 123456,
        "quantity": 1,
        "shipDate": "2025-08-04T12:00:00.000Z",
        "status": "placed",
        "complete": True
    }

    place_response = api.place_order(order_body)
    assert place_response.status_code == 200

    get_response = wait_for_order(api, order_id)
    assert get_response.status_code == 200

    order = get_response.json()
    assert order["id"] == order_id
    assert order["status"] == "placed"
    assert order["complete"] is True
