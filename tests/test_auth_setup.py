from pathlib import Path
from pages.login_page import LoginPage

PROJECT_ROOT = Path(__file__).resolve().parents[1]
AUTH_FILE = PROJECT_ROOT / "auth" / "auth.json"


def test_save_login_state(page):

    page.goto("https://www.saucedemo.com/")

    login_page = LoginPage(page)

    login_page.login("standard_user", "secret_sauce")

    assert "inventory.html" in page.url

    page.context.storage_state(path=str(AUTH_FILE))

    assert AUTH_FILE.exists()