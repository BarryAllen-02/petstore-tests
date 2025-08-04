import time
import random

def wait_for_pet(api, pet_id, retries=5, delay=1):
    for _ in range(retries):
        response = api.get_pet(pet_id)
        if response.status_code == 200:
            return response
        time.sleep(delay)
    return response

def wait_for_pet_deletion(api, pet_id, retries=5, delay=1):
    for _ in range(retries):
        response = api.get_pet(pet_id)
        if response.status_code == 404:
            return response
        time.sleep(delay)
    return response

def create_pet(api, name="TestDog", status="available"):
    pet_id = random.randint(100000, 999999)
    response = api.add_pet(pet_id, name, status)
    assert response.status_code == 200
    return pet_id, name, status

def wait_for_order(api, order_id, retries=5, delay=1):
    for attempt in range(retries):
        response = api.get_order(order_id)
        if response.status_code == 200:
            return response
        print(f"[wait_for_order] Попытка {attempt + 1}: заказ {order_id} не найден. Ждём {delay}с...")
        time.sleep(delay)
    return response

def wait_for_user(api, username, retries=5, delay=1):
    for attempt in range(retries):
        response = api.get_user(username)
        if response.status_code == 200:
            return response
        print(f"[wait_for_user] Попытка {attempt + 1}: пользователь '{username}' не найден. Повтор через {delay}с.")
        time.sleep(delay)
    return response
