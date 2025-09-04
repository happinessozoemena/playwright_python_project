from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.email_input = "#email"                     # unique id
        self.password_input = "#password"               # unique id
        self.login_button = "button[type='submit']"     # stable selector

    def goto(self, url: str):
        self.page.goto(url)
        self.page.wait_for_load_state("networkidle")

    def login(self, user: str, password: str):
        self.page.fill(self.email_input, user)
        self.page.fill(self.password_input, password)
        self.page.click(self.login_button)
        self.page.wait_for_load_state("networkidle")
