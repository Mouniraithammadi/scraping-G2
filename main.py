# from browser import insert_product , loadCookies , addCookies , get_products_url
from category import *
from selenium import webdriver
from selenium.webdriver.common.by import By

def loadCookies(text=None, path=None):
    if text:
        return json.loads(text)
    if path:
        with open(path, "r") as file:
            return json.load(file)


def addCookies( path=None):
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


driver = webdriver.Chrome("C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe")
# addCookies()
driver.get("https://www.g2.com/categories/crm")
xpath ='#product-list > div:nth-child(15) > ul > li:nth-child(8) > a'
input("check")
driver.find_element(By.CSS_SELECTOR, xpath).click()










# webdriver.Chrome().refresh()
# driver.refresh()
# driver.get("https://www.g2.com")
#
# # driver.get("https://www.g2.com/products/notion/reviews?page=3")
# from_ = int(input("from : "))
# to_ = int(input("to : "))
# cats = get_category()
#
# for cat in cats[from_:to_]:
#     get_products_url(  url=cat.get("url"))
#     print(f"id :{cat.get('id')}")
#     for sub_cat in cat.get("children"):
#
#         get_products_url( url=sub_cat.get("url"))
#         print(f"id :{sub_cat.get('id')}")
#

# js = '''
# divs = document.getElementsByClassName("product-card__info")
# var data = {}
# Array.from(divs).forEach( div => {
#     title = div.getElementsByTagName("a")[0].text
#     link = div.getElementsByTagName("a")[0].href
#     data[title] = link
# })
# return data ; '''
# js_last_index = '''return document.getElementsByClassName("pagination__named-link js-log-click pjax")[1].href ; '''
#
# from_ = int(input("from : "))
# to_ = int(input("to : "))
# cats = get_category()
#
# for cat in cats[from_:to_]:
#
#     print(f"id :{cat.get('id')}")
#     url = cat.get("url")
#     # driver.save_screenshot("check2.png")
#     print(2)
#     last_index = driver.execute_script(js_last_index)
#     last_index = int(str(last_index).replace("#product-list", "").split("page=")[-1])
#     print(f"last index : {last_index}")
#     for i in range(1, last_index + 1):
#         try:
#             driver.get(url + f"?page={i}")
#             data = driver.execute_script(js)
#             # todo,  insert function must be integrated
#             dt = []
#             for k, v in data.items():
#                 dt.append({"title": k, "url": v, "cat_slug": url.split("/")[-1]})
#             insert_product("product", dt)
#             print(f'{url.split("/")[-1]} ==> {i}')
#         except Exception as e:
#             print(f"error.... \nurl :  {url}?page={i}\n {e}")
