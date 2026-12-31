from pathlib import Path

def test_homepage(page):
    page.goto("https://www.saucedemo.com/")

    page.screenshot(path="screenshot.png")

    assert page.title() == "Swag Labs"