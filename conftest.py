import pytest
from playwright.sync_api import sync_playwright
from config.settings import HEADLESS

@pytest.fixture(scope='session')
def browser_context():
    p = sync_playwright().start()
    browser = p.chromium.launch(headless=HEADLESS, slow_mo=200)
    context = browser.new_context()
    yield context
    context.close()
    browser.close()
    p.stop()

@pytest.fixture()
def page(browser_context):
    page = browser_context.new_page()
    yield page
    page.close()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, 'rep_' + rep.when, rep)

@pytest.fixture(autouse=True)
def screenshot_on_failure(request, page):
    yield
    if hasattr(request.node, 'rep_call') and request.node.rep_call.failed:
        name = request.node.name.replace(' ', '_')
        page.screenshot(path=f'screenshots/{name}.png', full_page=True)
