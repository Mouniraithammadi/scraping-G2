from playwright.sync_api import Playwright, sync_playwright, expect
import time
print("playwright = sync_playwright().start()")

LOGIN2 = "#login-modal > div.modal-dialog > div > div.modal-body.signup-container > div > div > div.text-center > div:nth-child(1) > div > div:nth-child(3) > div > a > div > span"
LOGIN1 = "#nav > li:nth-child(7) > a"
# print("goto1")
def start_logined_page():
    playwright = sync_playwright().start()
    context = playwright.firefox.launch_persistent_context('profile', headless=False )
    # print("page = context.new_page()")
    page = context.pages[0]
    page.goto('https://www.g2.com', timeout=60000)

    page.evaluate(f'document.querySelector("{LOGIN1}").click()')
    page.evaluate(f'document.querySelector("{LOGIN2}").click()')
    return page


def create_profile():
    playwright = sync_playwright().start()
    context = playwright.firefox.launch_persistent_context('profile', headless=False )
    # print("page = context.new_page()")
    page = context.pages[0]
    page.goto('https://www.g2.com', timeout=60000)
    input("Type anything when you finish the login via google : ")
    context.close()
    page.close()


