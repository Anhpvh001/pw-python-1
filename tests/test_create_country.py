import os
import pytest
from config.settings import BASE_URL, USERNAME, PASSWORD
from pages.login_page import LoginPage
from pages.country_page import CountryPage

@pytest.mark.smoke
def test_create_country_success(page):
    login = LoginPage(page)
    country = CountryPage(page)

    login.goto(BASE_URL)
    login.login(USERNAME, PASSWORD)
    login.assert_logged_in()

    country.open_create_form(BASE_URL)

    flag_path = os.path.join(os.getcwd(), 'assets', 'flag_vn.png')
    country.fill_country_form(
        code='VN',
        name='Việt Nam',
        description='Quốc gia Đông Nam Á',
        flag_path=flag_path
    )

    country.submit()
    country.verify_country_in_list('Việt Nam')
