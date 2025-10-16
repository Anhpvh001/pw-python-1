from playwright.sync_api import Page

class CountryPage:
    def __init__(self, page: Page):
        self.page = page
        self.quan_tri_menu = page.get_by_text('Quản trị', exact=True)
        self.thiet_lap_menu = page.get_by_text('Thiết lập', exact=True)
        self.quoc_gia_menu = page.get_by_text('Quốc gia', exact=True)
        self.tao_moi_button = page.get_by_role('button', name='Tạo mới quốc gia')
        self.code_input = page.locator('input[name=\"code\"]')
        self.name_input = page.locator('input[name=\"name\"]')
        self.desc_input = page.locator('textarea[name=\"description\"]')
        self.flag_input = page.locator('input[type=\"file\"][name=\"flag\"]')
        self.save_button = page.get_by_role('button', name='Lưu thông tin')

    def open_create_form(self, base_url: str):
        self.page.goto(f'{base_url}/dashboard')
        self.quan_tri_menu.click()
        self.thiet_lap_menu.click()
        self.quoc_gia_menu.click()
        self.tao_moi_button.click()

    def fill_country_form(self, code: str, name: str, description: str = '', flag_path: str = None):
        self.code_input.fill(code)
        self.name_input.fill(name)
        if description:
            self.desc_input.fill(description)
        if flag_path:
            self.flag_input.set_input_files(flag_path)

    def submit(self):
        self.save_button.click()
        self.page.wait_for_selector('text=Thành công')

    def verify_country_in_list(self, name: str):
        self.page.wait_for_selector(f'text={name}')
        assert self.page.locator(f'text={name}').is_visible()
