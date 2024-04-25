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

driver = addCookies(driver=driver  )
driver.get("https://www.g2.com/products/notion/reviews?page=3")
t = input("::::")