from behave import given, when, then
from tests.api.api_client import APIClient
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from config import config
import json


@given('I have the API base URL "{base_url}"')
def step_impl(context, base_url):
    context.api_client = APIClient(base_url)


@given('I am using the API for the current environment')
def step_impl(context):
    env_config = config.get_current_config()
    api_url = env_config.get('api_url', 'https://jsonplaceholder.typicode.com')
    context.api_client = APIClient(api_url)


@when('I send a GET request to "{endpoint}"')
def step_impl(context, endpoint):
    context.response = context.api_client.get(endpoint)


@when('I send a POST request to "{endpoint}" with body:')
def step_impl(context, endpoint):
    # Parse the table data into a dictionary
    data = {}
    headings = context.table.headings
    for row in context.table:
        data[row[headings[0]]] = row[headings[1]]
    context.response = context.api_client.post(endpoint, json=data)


@then('the response status should be {status_code:d}')
def step_impl(context, status_code):
    assert context.response.status_code == status_code, f"Expected {status_code}, got {context.response.status_code}"


@then('the response should contain a list of users')
def step_impl(context):
    users = context.response.json()
    assert isinstance(users, list), "Response should be a list"
    assert len(users) > 0, "Users list should not be empty"
    assert "name" in users[0], "First user should have a name field"


@then('the response should contain the created user')
def step_impl(context):
    user = context.response.json()
    assert isinstance(user, dict), "Response should be a dictionary"
    assert "name" in user, "User should have a name field"
    assert "id" in user, "User should have an id field"