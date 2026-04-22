from behave import fixture, use_fixture
from playwright.sync_api import sync_playwright
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))
from config import config


@fixture
def browser_context(context):
    env_config = config.get_current_config()
    browser_name = env_config.get('browser', 'chromium')
    headless = env_config.get('headless', False)

    context.playwright = sync_playwright().start()

    if browser_name == 'chromium':
        context.browser = context.playwright.chromium.launch(headless=headless)
    elif browser_name == 'firefox':
        context.browser = context.playwright.firefox.launch(headless=headless)
    elif browser_name == 'webkit':
        context.browser = context.playwright.webkit.launch(headless=headless)
    else:
        context.browser = context.playwright.chromium.launch(headless=headless)

    context.context = context.browser.new_context()
    context.page = context.context.new_page()
    yield context.page
    context.page.close()
    context.context.close()
    context.browser.close()
    context.playwright.stop()


def before_all(context):
    use_fixture(browser_context, context)


def before_scenario(context, scenario):
    # Reset page if needed
    pass


def after_scenario(context, scenario):
    # Cleanup after scenario
    pass