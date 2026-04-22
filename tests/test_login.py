from tests.pages.login_page import LoginPage
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))
from config import config


def test_login(page):
    env_config = config.get_current_config()
    base_url = env_config.get('base_url', 'https://example.com')
    user = config.get_user('testuser')
    username = user.get('username', 'testuser')
    password = user.get('password', 'password123')

    login_page = LoginPage(page)
    login_page.navigate_to(f"{base_url}/login")
    login_page.login(username, password)
    # Add assertions
    assert "dashboard" in page.url.lower()