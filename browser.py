# from selenium.webdriver.chrome.options import Options
# import undetected_chromedriver as webdriver
# from selenium_stealth import stealth
import json
import time
from files import check_slug, insert_product, progress, get_category
from browser_base import *

js2 = ''' var divs = document.getElementsByClassName("product-card x-software-component-card");
var arry = [];
Array.from(divs).forEach(div => {
    var data = {};
    try {
        data["title"] = div.getElementsByClassName("d-ib c-midnight-100 js-log-click")[0].text;
    } catch (error) {
        data["title"] = null;
    }
    try {
        data["link"] = div.getElementsByTagName("a")[0].href;
    } catch (error) {
        data["link"] = null;
    }
    try {
        data["disc"] = div.getElementsByTagName("p")[0].textContent;
    } catch (error) {
        data["disc"] = null;
    }
    try {
        data["scor"] = div.getElementsByClassName("d-f ai-c fw-w")[0].getElementsByClassName("fw-semibold")[0].textContent;
    } catch (error) {
        data["scor"] = null;
    }
    try {
        data["review_count"] = div.getElementsByClassName("d-f ai-c fw-w")[0].getElementsByClassName("pl-4th")[0].textContent;
    } catch (error) {
        data["review_count"] = null;
    }
    arry.push(data);
});
arry;
'''

scrol = "window.scrollTo(0, document.body.scrollHeight);"
btns_open = """var btns = document.getElementsByClassName("js-truncate white-space-no-wrap link") 
            Array.from(btns).forEach(function(btn){btn.click()})"""
js = """
    var divs = document.getElementsByClassName("product-card x-software-component-card")
    var arry = []
    Array.from(divs).forEach( div => {
        var data = {}
        data["title"] = div.getElementsByClassName("d-ib c-midnight-100 js-log-click")[0].text
        data["link"] = div.getElementsByTagName("a")[0].href

    // div.getElementsByClassName("js-truncate white-space-no-wrap link" )[0].click()
        data["disc"] = div.getElementsByTagName("p")[0].textContent
        data["scor"] = div.getElementsByClassName("d-f ai-c fw-w")[0].getElementsByClassName("fw-semibold")[0].textContent
        data["review_count"] =div.getElementsByClassName("d-f ai-c fw-w")[0].getElementsByClassName("pl-4th")[0].textContent
        arry.push(data)
        // data["descrption"] = div.getElementsByClassName("product-listing__paragraph x-truncate-revealer-initialized" )[0].content

    })
    arry"""
js_last_index = """document.getElementsByClassName("pagination__named-link js-log-click pjax")[1].href ; """


def insert_products_url(driver, url, thread_name):
    """
    this fucntion is for extracting the products name and url from a page of categorys ,
    so you need to put a valid url of category"""

    driver.goto(url, wait_until="domcontentloaded")
    # time.sleep(4)
    # driver.save_screenshot("check2.png")
    try:
        last_index = driver.evaluate(js_last_index)
        last_index = int(str(last_index).replace("#product-list", "").split("page=")[-1])
    except Exception as e:
        last_index = 1

    print(f"last index : {last_index}")
    for i in range(1, last_index + 1):
        index_progres = {"category": url, "index": i}
        try:
            driver.goto(url + f"?page={i}", wait_until="domcontentloaded")
            while driver.title == "Just a moment...":
                # time.sleep(1)
                # check_box = driver.locator('.ctp-checkbox-label input[type="checkbox"]')
                # sleet(2)
                # if check_box.exists():
                #     check_box.check()
                # time.sleep(5)
                driver.refresh()
            time.sleep(2)
            driver.evaluate(scrol)
            print("scroll")
            time.sleep(3)
            driver.evaluate(btns_open)
            print("btns_open")
            time.sleep(2)
            try:
                data = driver.evaluate(js)
            except Exception as e:
                data = driver.evaluate(js2)

            print("data")
            data = data
            # todo,  insert function must be integrated

            insert_product("product_" + thread_name, data)
            progress(thread_id=thread_name, index=index_progres)
            print(f'{url.split("/")[-1]} ==> {i}')
        except Exception as e:
            open("notDone.txt", "a").write(url + f"?page={i}\n")
            print(f"error.... \nurl :  {url}?page={i}\n {e}")

# def insert_products_url(url):
#     global driver
#     driver.get(url)
#     time.sleep(5)
#     print(1)
#     """
#     this fucntion is for extracting the products name and url from a page of categorys ,
#     so you need to put a valid url of category"""
#
#     js = """
#     divs = document.getElementsByClassName("product-card__info")
#     var data = {}
#     Array.from(divs).forEach( div => {
#         title = div.getElementsByTagName("a")[0].text
#         link = div.getElementsByTagName("a")[0].href
#         data[title] = link
#     })
#     return data ; """
#     js_last_index = """return document.getElementsByClassName("pagination__named-link js-log-click pjax")[1].href ; """
#     driver.save_screenshot("check2.png")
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


# def insert_reviews(driver, url):
#     driver.get(url)
#     js_last_page = """ return document.querySelector("#reviews > div.nested-ajax-loading > div:nth-child(28) > ul > li:nth-child(8) > a").href ;"""
#     js = """    var divs = document.getElementsByClassName("paper__bd")
#                 var data = []
#                 Array.from(divs).forEach(function(div){
#                     title = div.getElementsByClassName("pjax")[0].content
#                     text = div.getElementsByClassName("formatted-text")[0].content
#                     data.push({"title":title , "text":text})
#                 })
#                 return data;"""
#
#     last_index = driver.execute_script(js_last_page)
#     last_index = int(str(last_index).split("page=")[-1])
#     print(f"last index : {last_index}")
#     for i in range(1, last_index + 1):
#         try:
#             driver.get(url + f"?page={i}")
#             data = driver.execute_script(js)
#             # todo,  insert function must be integrated
#             dt = []
#             for div in data:
#                 dt.append({"title": div.get("title"), "text": div.get("text")})
#             insert_product("reviews", dt)
#             print(f'{url.split("/")[-1]} ==> {i}')
#         except Exception as e:
#             print(f"error.... \nurl :  {url}?page={i}\n {e}")
#     return True


# def Driver():
#     options = Options()
#     # your= can specify the path to your browser or your profile by doing this
#     # options.binary_location = r"C:\...."
#     options.add_argument("--headless=chrome")
#     options.add_argument("start-maximized")
#     options.add_experimental_option("excludeSwitches", ["enable-automation"])
#     options.add_experimental_option("useAutomationExtension", False)
#     driver = webdriver.Chrome(options=options)
#     stealth(
#         driver,
#         languages=["en-US", "en"],
#         vendor="Google Inc.",
#         platform="Win32",
#         webgl_vendor="Intel Inc.",
#         renderer="Intel Iris OpenGL Engine",
#         fix_hairline=True,
#     )
#     return driver


# def addCookies(driver, path=None):
#     """
#     this function is for loading cookies into a driver to skip captcha or cloudflare ...."""
#
#     driver.get("https://www.g2.com")
#     # print(driver.title)
#     if path is None:
#         cookies = loadCookies(path="cookies.json")
#     else:
#         cookies = loadCookies(path=path)
#     if cookies is not None:
#         for cookie in cookies:
#             cookie["sameSite"] = str(cookie["sameSite"])
#             if str(cookie["sameSite"]) in ["Strict", "Lax", "None"]:
#                 print("cookie ")
#                 try:
#                     driver.add_cookie(cookie)
#                 except Exception:
#                     return None
#     return driver


# def loadCookies(text=None, path=None):
#     if text:
#         return json.loads(text)
#     if path:
#         with open(path, "r") as file:
#             return json.load(file)

