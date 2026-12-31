
from utilities.helpers import open_website, enter_text, click_button


def test_login(page):
    open_website(page, "https://www.saucedemo.com/")

    username = page.locator("#user-name")
    password = page.locator("#password")
    login = page.locator("#login-button")

    enter_text(username, "standard_user")
    enter_text(password, "secret_sauce")
    click_button(login)

    assert "inventory.html" in page.url
