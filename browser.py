from selenium import webdriver
import json

driver = webdriver.Chrome()


def loadCookies(text=None, path=None):
    if text:
        return json.loads(text)
    if path:
        with open(path, "r") as file:
            return json.load(file)


def addCookies(driver, path=None):
    """
    this function is for loading cookies into a driver to skip captcha or cloudflare ...."""

    driver.get("https://www.g2.com/products/notion/reviews?page=3")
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


# driver = addCookies(driver=driver  )
# driver.get("https://www.g2.com/products/notion/reviews?page=3")
# t = input("::::")
def get_products(driver, url):
    """
    this fucntion is for extracting the products name and url from a page of categorys ,
    so you need to put a valid url of category"""

    js = """
    divs = document.getElementsByClassName("product-card__info")
    var data = {}
    Array.from(divs).forEach( div => {
        title = div.getElementsByTagName("a")[0].text 
        link = div.getElementsByTagName("a")[0].href
        data[title] = link
    })
    return data ; """
    driver.get(url)
    # time.sleep(2)
    products = driver.execute_script(js)
    return products


print(
    get_products(
        driver=addCookies(driver=driver), url="https://www.g2.com/categories/crm"
    )
)
