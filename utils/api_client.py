import requests

BASE_URL = "https://petstore.swagger.io/v2"

class PetstoreAPI:
    def __init__(self):
        self.session = requests.Session()

    # ----------- PET ENDPOINTS -----------

    def add_pet(self, pet_id, name, status):
        url = f"{BASE_URL}/pet"
        body = {
            "id": pet_id,
            "name": name,
            "photoUrls": [],
            "status": status
        }
        return self.session.post(url, json=body)

    def get_pet(self, pet_id):
        return self.session.get(f"{BASE_URL}/pet/{pet_id}")

    def update_pet(self, pet_id, name, status):
        url = f"{BASE_URL}/pet"
        body = {
            "id": pet_id,
            "name": name,
            "photoUrls": [],
            "status": status
        }
        return self.session.put(url, json=body)

    def delete_pet(self, pet_id):
        return self.session.delete(f"{BASE_URL}/pet/{pet_id}")

    def find_pets_by_status(self, status):
        return self.session.get(f"{BASE_URL}/pet/findByStatus", params={"status": status})

    def upload_pet_image(self, pet_id, file_path):
        url = f"{BASE_URL}/pet/{pet_id}/uploadImage"
        with open(file_path, "rb") as file:
            files = {"file": file}
            return self.session.post(url, files=files)

    def update_pet_with_form(self, pet_id, name=None, status=None):
        url = f"{BASE_URL}/pet/{pet_id}"
        data = {}
        if name:
            data["name"] = name
        if status:
            data["status"] = status
        return self.session.post(url, data=data)

    # ----------- STORE ENDPOINTS -----------

    def get_inventory(self):
        return self.session.get(f"{BASE_URL}/store/inventory")

    def place_order(self, order_body):
        return self.session.post(f"{BASE_URL}/store/order", json=order_body)

    def get_order(self, order_id):
        return self.session.get(f"{BASE_URL}/store/order/{order_id}")

    def delete_order(self, order_id):
        return self.session.delete(f"{BASE_URL}/store/order/{order_id}")

    # ----------- USER ENDPOINTS -----------

    def create_user(self, user_body):
        return self.session.post(f"{BASE_URL}/user", json=user_body)

    def get_user(self, username):
        return self.session.get(f"{BASE_URL}/user/{username}")

    def update_user(self, username, user_body):
        return self.session.put(f"{BASE_URL}/user/{username}", json=user_body)

    def delete_user(self, username):
        return self.session.delete(f"{BASE_URL}/user/{username}")

    def login_user(self, username, password):
        return self.session.get(f"{BASE_URL}/user/login", params={"username": username, "password": password})

    def logout_user(self):
        return self.session.get(f"{BASE_URL}/user/logout")

    def create_users_with_array(self, users):
        return self.session.post(f"{BASE_URL}/user/createWithArray", json=users)

    def create_users_with_list(self, users):
        return self.session.post(f"{BASE_URL}/user/createWithList", json=users)
