from os import name


class LoginPage:
    def __init__(self, page):
        self.page = page

        self.username =  page.get_by_placeholder("Username")
        self.password = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button",name = "Login")
        self.error_message = page.locator('[data-test="error"]')

    def enter_username(self,username):
        self.username.fill(username)
    def enter_password(self,password):
        self.password.fill(password)
    def click_login(self):
        self.login_button.click()

    def get_error_message(self):
            return self.error_message.inner_text()

    def login(self,username,password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()