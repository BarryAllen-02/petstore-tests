import random
from utils.helpers import wait_for_user

def test_create_and_get_user(api):
    username = f"user_{random.randint(10000, 99999)}"
    user_body = {
        "id": random.randint(10000, 99999),
        "username": username,
        "firstName": "Test",
        "lastName": "User",
        "email": "test@example.com",
        "password": "1234",
        "phone": "1234567890",
        "userStatus": 1
    }

    create_response = api.create_user(user_body)
    assert create_response.status_code == 200

    get_response = wait_for_user(api, username)
    assert get_response.status_code == 200

    user = get_response.json()
    assert user["username"] == username
    assert user["firstName"] == "Test"
    assert user["email"] == "test@example.com"

def test_login_user(api):
    username = f"user_{random.randint(10000, 99999)}"
    user_body = {
        "id": random.randint(10000, 99999),
        "username": username,
        "firstName": "Test",
        "lastName": "User",
        "email": "test@example.com",
        "password": "pass123",
        "phone": "1234567890",
        "userStatus": 1
    }

    create_response = api.create_user(user_body)
    assert create_response.status_code == 200

    login_response = api.login_user(username, "pass123")
    assert login_response.status_code == 200
    assert "logged in user session" in login_response.text
