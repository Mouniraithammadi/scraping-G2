from playwright.sync_api import Playwright, sync_playwright, expect
import time

playwright = sync_playwright().start()
context = playwright.firefox.launch_persistent_context('profile', headless=False)
page = context.new_page()

page.goto('https://www.google.com', timeout=60000)
input('fff')
page.goto('https://www.g2.com', timeout=60000)
time.sleep(3)

while True:
    page.goto('https://www.g2.com/categories/crm', timeout=60000)
    time.sleep(3)

