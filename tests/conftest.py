import pytest
from playwright.sync_api import Playwright, Browser, BrowserContext, Page
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))
from config import config


@pytest.fixture(scope="session")
def browser_context(playwright: Playwright) -> BrowserContext:
    env_config = config.get_current_config()
    browser_name = env_config.get('browser', 'chromium')
    headless = env_config.get('headless', False)

    if browser_name == 'chromium':
        browser = playwright.chromium.launch(headless=headless)
    elif browser_name == 'firefox':
        browser = playwright.firefox.launch(headless=headless)
    elif browser_name == 'webkit':
        browser = playwright.webkit.launch(headless=headless)
    else:
        browser = playwright.chromium.launch(headless=headless)

    context = browser.new_context()
    yield context
    context.close()
    browser.close()


@pytest.fixture
def page(browser_context: BrowserContext) -> Page:
    page = browser_context.new_page()
    yield page
    page.close()