from config import BASE_URL
import requests


class OrderApi:
    def __init__(self, token):
        self.base_url = BASE_URL
        self.headers = {
            "Authorization": f"Bearer {token}",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/157.0.0.0",
            "Origin": "http://localhost:5173",
            "Referer": "http://localhost:5173/",
        }

    def get_order_list(self, orderState=0, page=1, pageSize=2):
        url = f"{self.base_url}/member/order"
        params = {"orderState": orderState, "page": page, "pageSize": pageSize}

        response = requests.get(url, headers=self.headers, params=params)
        return response
