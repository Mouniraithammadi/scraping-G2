# from browser import insert_product , loadCookies , addCookies , get_products_url
from category import *
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome import options


def loadCookies(text=None, path=None):
    if text:
        return json.loads(text)
    if path:
        with open(path, "r") as file:
            return json.load(file)


def addCookies(path=None):
    """
    this function is for loading cookies into a driver to skip captcha or cloudflare ...."""
    global driver
    driver.get("https://www.g2.com/categories/crm")
    # print(driver.title)
    if path is None:
        cookies = loadCookies(path="cookies.json")
    else:
        cookies = loadCookies(path=path)
    if cookies is not None:
        for cookie in cookies:
            cookie["sameSite"] = str(cookie["sameSite"])
            if str(cookie["sameSite"]) in ["Strict", "Lax", "None"]:
                print("cookie ")
                try:
                    driver.add_cookie(cookie)
                except Exception:
                    return None
    return driver


OPTIONS = options.Options()
driver = webdriver.Chrome()
# addCookies()
driver.get("https://www.g2.com/categories/crm")
xpath = "#product-list > div:nth-child(15) > ul > li:nth-child(8) > a"
input("check")
driver.find_element(By.CSS_SELECTOR, xpath).click()
