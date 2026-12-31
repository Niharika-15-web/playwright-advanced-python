import json
from pathlib import Path
import pytest

from pages.login_page import LoginPage

DATA_FILE = Path(__file__).resolve().parents[1] / "test_data" / "users.json"

with open(DATA_FILE, "r", encoding="utf-8") as file:
    test_users = json.load(file)


@pytest.mark.parametrize("user", test_users)
def test_login_scenarios(page, user):

    page.goto("https://www.saucedemo.com/")

    login_page = LoginPage(page)

    login_page.login(
        user["username"],
        user["password"]
    )

    if user["expected"] == "success":
        assert "inventory.html" in page.url

    else:
        assert login_page.get_error_message() == user["expected_error"]