from config.settings import BASE_URL, USERNAME, PASSWORD
from pages.login_page import LoginPage

def test_login(page):
    print("BASE_URL:", BASE_URL)
    print("USERNAME:", USERNAME)
    print("PASSWORD loaded:", bool(PASSWORD))

    page.goto(BASE_URL)

    login_page = LoginPage(page)
    login_page.login(USERNAME, PASSWORD)

    print("Current URL:", page.url)

    print("Error visible:", login_page.error_message.is_visible())

    if login_page.error_message.is_visible():
        print("Login error:", login_page.get_error_message())

    assert "inventory.html" in page.url
