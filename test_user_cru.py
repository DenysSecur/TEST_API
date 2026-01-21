import unittest
import requests
from faker import Faker
import json

fake = Faker()
API_TOKEN = "c3c603f5fd755943a28ac80e4ce5e24f"
BASE_URL = "https://favqs.com/api"

HEADERS = {
    "Authorization": f"Token token={API_TOKEN}",
    "Content-Type": "application/json"
}

class TestFavqsAPI(unittest.TestCase):

    @classmethod
    def setUpClass(cls):

        cls.login = fake.user_name()
        cls.email = fake.email()
        cls.password = fake.password()
        cls.user_token = None

    def test_create_user(self):
        url = f"{BASE_URL}/users"
        payload = json.dumps({
            "user": {
                "login": self.login,
                "email": self.email,
                "password": self.password
            }
        })

        response = requests.post(url, headers=HEADERS, data=payload)
        TestFavqsAPI.user_token = response.json()["User-Token"]
        self.assertEqual(response.json()["login"], self.login)

    def test_get_info_user(self):
        user_headers = {
            "Authorization": f"Token token={API_TOKEN}",
            "User-Token": TestFavqsAPI.user_token,
            "Content-Type": "application/json"
        }

        get_url = f"{BASE_URL}/users/{self.login}"
        response = requests.get(get_url, headers=user_headers)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["login"], self.login)

    def test_update_user(self):
        old_login = self.login

        new_login = fake.user_name()
        new_email = fake.email()
        payload = json.dumps({
            "user": {
                "login": new_login,
                "email": new_email,
            }
        })

        user_headers = {
            "Authorization": f"Token token={API_TOKEN}",
            "User-Token": TestFavqsAPI.user_token,
            "Content-Type": "application/json"
        }

        get_url = f"{BASE_URL}/users/{old_login}"
        response = requests.put(get_url, headers=user_headers, data=payload)
        print(response.json())

        self.login = new_login
        self.email = new_email

        get_url = f"{BASE_URL}/users/{self.login}"
        response = requests.get(get_url, headers=user_headers)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["login"], self.login)
        self.assertEqual(response.json()["account_details"]["email"], self.email)
