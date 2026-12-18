import requests
from config import BASE_URL


class LoginApi:
    def __init__(self):
        self.base_url = BASE_URL
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/157.0.0.0",
            "Origin": "http://localhost:5173",
            "Referer": "hhtp://localhost:5173/",
        }

    def login(self, account, password):
        url = f"{self.base_url}/login"
        payload = {"account": account, "password": password}

        response = requests.post(url, json=payload, headers=self.headers)
        return response
