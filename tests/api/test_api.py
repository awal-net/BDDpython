import pytest
from .api_client import APIClient
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from config import config


class TestAPI:
    def test_get_users(self):
        env_config = config.get_current_config()
        api_url = env_config.get('api_url', 'https://jsonplaceholder.typicode.com')
        client = APIClient(api_url)
        response = client.get("/users")
        assert response.status_code == 200
        users = response.json()
        assert len(users) > 0
        assert "name" in users[0]