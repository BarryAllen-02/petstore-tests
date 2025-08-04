import pytest
import time
from utils.helpers import wait_for_pet, wait_for_pet_deletion, create_pet


def test_add_pet(api):
    pet_id, name, status = create_pet(api, "AddDog")
    response = wait_for_pet(api, pet_id, retries=10, delay=1)
    assert response.status_code == 200
    pet = response.json()
    assert pet["id"] == pet_id
    assert pet["name"] == name
    assert pet["status"] == status


def test_get_pet_by_id(api):
    pet_id, name, status = create_pet(api, "GetDog")
    response = wait_for_pet(api, pet_id, retries=10, delay=1)
    assert response.status_code == 200
    pet = response.json()
    assert pet["id"] == pet_id
    assert pet["name"] == name
    assert pet["status"] == status


def test_update_pet(api):
    pet_id, _, _ = create_pet(api, "InitialDog", "available")
    updated_name = "UpdatedDog"
    updated_status = "sold"

    update_response = api.update_pet(pet_id, updated_name, updated_status)
    assert update_response.status_code == 200

    for _ in range(10):
        get_response = api.get_pet(pet_id)
        if get_response.status_code == 200:
            pet = get_response.json()
            if pet["name"] == updated_name and pet["status"] == updated_status:
                break
        time.sleep(1)
    else:
        pytest.fail("Pet was not updated after several retries")

    assert pet["name"] == updated_name
    assert pet["status"] == updated_status


def test_delete_pet(api):
    pet_id, name, status = create_pet(api, "DeleteDog")
    response = wait_for_pet(api, pet_id, retries=10, delay=1)
    assert response.status_code == 200

    delete_response = api.delete_pet(pet_id)
    assert delete_response.status_code in [200, 404]

    deleted_check = wait_for_pet_deletion(api, pet_id, retries=10, delay=1)
    assert deleted_check.status_code == 404


def test_find_pets_by_status(api):
    pet_id, name, status = create_pet(api, "FindableDog", "available")

    for _ in range(10):
        find_response = api.find_pets_by_status("available")
        assert find_response.status_code == 200
        pets = find_response.json()
        if any(pet["id"] == pet_id for pet in pets):
            break
        time.sleep(1)
    else:
        pytest.fail("Added pet not found in findByStatus list")

    assert True


def test_update_pet_with_form(api):
    pet_id, _, _ = create_pet(api, "FormDog", "available")
    wait_response = wait_for_pet(api, pet_id, retries=10, delay=1)
    assert wait_response.status_code == 200

    new_name = "FormUpdatedDog"
    new_status = "sold"

    form_response = api.update_pet_with_form(pet_id, name=new_name, status=new_status)

    if form_response.status_code == 404:
        pytest.skip("Endpoint update_pet_with_form is not implemented on the server (404 received)")

    assert form_response.status_code == 200

    updated_pet = wait_for_pet(api, pet_id, retries=10, delay=1).json()
    assert updated_pet["name"] == new_name
    assert updated_pet["status"] == new_status
