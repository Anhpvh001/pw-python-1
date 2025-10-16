from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_input = page.locator('input[name=\"username\"]')
        self.password_input = page.locator('input[name=\"password\"]')
        self.login_button = page.get_by_role('button', name='Đăng nhập').or_(page.get_by_role('button', name='Login'))

    def goto(self, base_url: str):
        self.page.goto(f'{base_url}/login')

    def login(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def assert_logged_in(self):
        self.page.wait_for_selector('text=Dashboard')
