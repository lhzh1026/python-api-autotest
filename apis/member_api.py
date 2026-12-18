from config import BASE_URL
import requests


class MemberApi:
    def __init__(self, token):
        self.base_url = BASE_URL
        self.headers = {
            "Authorization": f"Bearer {token}",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36",
            "Referer": "http://localhost:5173/",
            "Origin": "http://localhost:5173",
        }

    def member(self, limit):
        url = f"{self.base_url}/goods/relevant"
        payload = {"limit": limit}

        response = requests.get(url, params=payload, headers=self.headers)
        return response
