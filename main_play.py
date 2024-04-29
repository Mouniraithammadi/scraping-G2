from playwright.sync_api import Playwright, sync_playwright, expect
import time
print("playwright = sync_playwright().start()")
playwright = sync_playwright().start()
url = "https://www.g2.com/categories/crm"
print("context = playwright.firefox.launch_persistent_context('profile', headless=False)")
context = playwright.firefox.launch_persistent_context('profile', headless=False )
# print("page = context.new_page()")
page = context.pages[0]

# print("goto1")
page.goto('https://www.g2.com', timeout=60000)
rslt = page.evaluate('document.getElementById("main").textContent')
print(rslt)
input('fff')
# time.sleep(3)
# page.goto('https://www.g2.com', timeout=60000)
# input('fff')
# time.sleep(3)

# while True:
#     page.goto('https://www.g2.com/categories/crm', timeout=60000)
#     time.sleep(3)

