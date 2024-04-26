from selenium import webdriver
# from selenium.webdriver.chrome.options import Options
import json
# options = Options()
# options.add_argument("--headless")




def insert_product(data_type, data):
    with open(f"product_urls.jsonl", "a") as f:
        f.write(json.dumps(data))
        f.write("\n")
    return data

def Driver():
    return webdriver.Chrome()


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

driver = addCookies(Driver())
# driver = addCookies(driver=driver  )
# driver.get("https://www.g2.com/products/notion/reviews?page=3")
# t = input("::::")
def get_products_url(  url):
    global driver
    driver.get(url)
    print(1)
    """
    this fucntion is for extracting the products name and url from a page of categorys ,
    so you need to put a valid url of category"""

    js = '''
    divs = document.getElementsByClassName("product-card__info")
    var data = {}
    Array.from(divs).forEach( div => {
        title = div.getElementsByTagName("a")[0].text 
        link = div.getElementsByTagName("a")[0].href
        data[title] = link
    })
    return data ; '''
    js_last_index = '''return document.getElementsByClassName("pagination__named-link js-log-click pjax")[1].href ; '''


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




def get_reviews(driver, url):
    driver.get(url)
    js_last_page = """ return document.querySelector("#reviews > div.nested-ajax-loading > div:nth-child(28) > ul > li:nth-child(8) > a").href ;"""
    js = """ """
    reviews = driver.execute_script(js)
    return

    # print(get_products(driver=addCookies(driver=driver  ) , url="https://www.g2.com/categories/crm"))
