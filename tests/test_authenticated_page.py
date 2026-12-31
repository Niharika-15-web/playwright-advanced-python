from pathlib import Path


def test_open_products_without_login(browser):

    project_root = Path(__file__).resolve().parents[1]
    auth_file = project_root / "auth" / "auth.json"

    context = browser.new_context(
        storage_state=str(auth_file)
    )

    page = context.new_page()

    page.goto("https://www.saucedemo.com/inventory.html")

    assert "inventory.html" in page.url

    context.close()