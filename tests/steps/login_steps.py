from behave import given, when, then
from tests.pages.login_page import LoginPage
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from config import config


@given('I am on the login page')
def step_impl(context):
    env_config = config.get_current_config()
    base_url = env_config.get('base_url', 'https://example.com')
    context.login_page = LoginPage(context.page)
    context.login_page.navigate_to(f"{base_url}/login")


@given('I am on the login page for environment "{env}"')
def step_impl(context, env):
    env_config = config.get_environment(env)
    base_url = env_config.get('base_url', 'https://example.com')
    context.login_page = LoginPage(context.page)
    context.login_page.navigate_to(f"{base_url}/login")


@when('I enter valid credentials')
def step_impl(context):
    user = config.get_user('testuser')
    username = user.get('username', 'testuser')
    password = user.get('password', 'password123')
    context.login_page.enter_username(username)
    context.login_page.enter_password(password)


@when('I enter credentials for user "{user_name}"')
def step_impl(context, user_name):
    user = config.get_user(user_name)
    username = user.get('username', user_name)
    password = user.get('password', 'password123')
    context.login_page.enter_username(username)
    context.login_page.enter_password(password)


@when('I click the login button')
def step_impl(context):
    context.login_page.click_login()


@then('I should be logged in successfully')
def step_impl(context):
    # Add assertion for successful login, e.g., check URL or element
    assert "dashboard" in context.page.url.lower()  # Example assertion