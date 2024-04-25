from selenium import webdriver
from selenium.webdriver.common.by import By
import json

driver = webdriver.Chrome()

def loadCookies(text=None, path=None):
    if text:
        return json.loads(text)
    if path:
        with open(path, 'r') as file:
            return json.load(file)

def addCookies(driver , path=None  ):
    '''
    this function is for loading cookies into a driver to skip captcha or cloudflare ....'''
    
    driver.get("https://www.g2.com/products/notion/reviews?page=3")
    # print(driver.title)
    if path ==None:
        cookies = loadCookies(path="cookies.json")
    else:
        cookies = loadCookies(path=path)
        
        
    for cookie in cookies:
        cookie["sameSite"] = str(cookie["sameSite"])
        if str(cookie["sameSite"]) in ["Strict", "Lax", "None"]:
            print("cookie ")
            try:
                driver.add_cookie(cookie)
            except Exception as e:
                return None
    return driver

# driver = addCookies(driver=driver  )
# driver.get("https://www.g2.com/products/notion/reviews?page=3")
# t = input("::::")
def get_products(driver , url):
    '''
    this fucntion is for extracting the products name and url from a page of categorys ,
    so you need to put a valid url of category
    return {title : url}
    '''
    
    js = '''
    divs = document.getElementsByClassName("product-card__info")
    var data = {}
    Array.from(divs).forEach( div => {
        title = div.getElementsByTagName("a")[0].text 
        link = div.getElementsByTagName("a")[0].href
        data[title] = link
    })
    return data ; '''
    driver.get(url)
    # time.sleep(2)
    products = driver.execute_script(js)
    
    return products
def get_reviews(driver , url):
    driver.get(url)
    js_last_page = """ return document.querySelector("#reviews > div.nested-ajax-loading > div:nth-child(28) > ul > li:nth-child(8) > a").href ;"""
    js =""" """
    reviews  =  driver.execute_script(js)
    return 

# print(get_products(driver=addCookies(driver=driver  ) , url="https://www.g2.com/categories/crm"))