import requests
from typing import Dict, Any


class APIClient:
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.session = requests.Session()

    def get(self, endpoint: str, params: Dict[str, Any] = None) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        return self.session.get(url, params=params)

    def post(self, endpoint: str, data: Dict[str, Any] = None, json: Dict[str, Any] = None) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        return self.session.post(url, data=data, json=json)

    def put(self, endpoint: str, data: Dict[str, Any] = None, json: Dict[str, Any] = None) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        return self.session.put(url, data=data, json=json)

    def delete(self, endpoint: str) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        return self.session.delete(url)