from playwright.sync_api import sync_playwright
def test_homepage_title():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("https://demoqa.com/")
        assert "demosite" in page.title()
        browser.close() 
def test_text_box_page_loads():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("https://demoqa.com/text-box")
        assert page.locator("#userName").is_visible()
        assert page.locator("#userEmail").is_visible()
        browser.close
def test_fill_text_box():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("https://demoqa.com/text-box")
        page.fill("#userName","Danil QA")
        page.fill("#userEmail","danil@test.com")
        page.click("#submit")
        assert page.locator("#output").is_visible()
        browser.close()
