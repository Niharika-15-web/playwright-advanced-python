def open_website(page,url):
    page.goto(url)

def enter_text(locator,text):
    locator.fill(text)

def click_button(locator):
    locator.click()

def get_text(locator):
    return locator.inner_text()


