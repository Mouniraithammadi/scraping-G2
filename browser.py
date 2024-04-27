from selenium.webdriver.chrome.options import Options
import undetected_chromedriver as webdriver
from selenium_stealth import stealth
import json
import time

options = Options()
# options.add_argument("--headless=chrome")
options.add_argument("start-maximized")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option("useAutomationExtension", False)


def insert_product(data_type, data):
    with open(f"{data_type}.jsonl", "a") as f:
        f.write(json.dumps(data))
        f.write("\n")
    return data


def Driver():
    return webdriver.Chrome(options=options)


def loadCookies(text=None, path=None):
    if text:
        return json.loads(text)
    if path:
        with open(path, "r") as file:
            return json.load(file)


def addCookies(driver, path=None):
    """
    this function is for loading cookies into a driver to skip captcha or cloudflare ...."""

    driver.get("https://www.g2.com")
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



# driver = addCookies(Driver())
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("start-maximized")
# driver = webdriver.Chrome(options=options)
driver = webdriver.Chrome(headless=True, use_subprocess=False)
driver = addCookies(driver=driver, path="cookies.json")
stealth(
    driver,
    languages=["en-US", "en"],
    vendor="Google Inc.",
    platform="Win32",
    webgl_vendor="Intel Inc.",
    renderer="Intel Iris OpenGL Engine",
    fix_hairline=True,
)

# driver = addCookies(driver=driver  )
# driver.get("https://www.g2.com/products/notion/reviews?page=3")


# t = input("::::")


def insert_products_url(  url):
    # global driver

    driver.get(url)
    time.sleep(5)
    print(1)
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
    js_last_index = """return document.getElementsByClassName("pagination__named-link js-log-click pjax")[1].href ; """

    driver.save_screenshot("check2.png")
    print(2)
    last_index = driver.execute_script(js_last_index)
    last_index = int(str(last_index).replace("#product-list", "").split("page=")[-1])
    print(f"last index : {last_index}")
    for i in range(1, last_index + 1):
        try:
            driver.get(url + f"?page={i}")
            data = driver.execute_script(js)
            # todo,  insert function must be integrated
            dt = []
            for k, v in data.items():
                dt.append({"title": k, "url": v, "cat_slug": url.split("/")[-1]})
            insert_product("product", dt)
            print(f'{url.split("/")[-1]} ==> {i}')
        except Exception as e:
            print(f"error.... \nurl :  {url}?page={i}\n {e}")

    # time.sleep(2)


def insert_reviews(driver, url):
    driver.get(url)
    js_last_page = """ return document.querySelector("#reviews > div.nested-ajax-loading > div:nth-child(28) > ul > li:nth-child(8) > a").href ;"""
    js = """    var divs = document.getElementsByClassName("paper__bd")
                var data = []
                Array.from(divs).forEach(function(div){
                    title = div.getElementsByClassName("pjax")[0].content 
                    text = div.getElementsByClassName("formatted-text")[0].content
                    data.push({"title":title , "text":text})
                })
                return data;"""


    last_index = driver.execute_script(js_last_page)
    last_index = int(str(last_index).split("page=")[-1])
    print(f"last index : {last_index}")
    for i in range(1, last_index + 1):
        try:
            driver.get(url + f"?page={i}")
            data = driver.execute_script(js)
            # todo,  insert function must be integrated
            dt = []
            for div in data:
                dt.append({"title": div.get("title"), "text": div.get("text")})
            insert_product("reviews", dt)
            print(f'{url.split("/")[-1]} ==> {i}')
        except Exception as e:
            print(f"error.... \nurl :  {url}?page={i}\n {e}")
    return True

    # print(get_products(driver=addCookies(driver=driver  ) , url="https://www.g2.com/categories/crm"))


with open("./category.json") as f:
    data = json.load(f)
    print(data)
    for url in data[0]["children"]:
        print(url["url"])
        print(insert_products_url(url["url"]))
        time.sleep(4)
        # get_products_url(url)
