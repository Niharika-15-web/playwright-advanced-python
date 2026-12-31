def test_video_recording(page):
     page.goto("https://www.saucedemo.com/")
     page.fill("#user-name", "standard_user")
     page.fill("#password", "secret_sauce")
     page.click("#login-button")
     assert "inventory.html" in page.url


