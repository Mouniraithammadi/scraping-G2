from browser import insert_product , loadCookies , addCookies , get_products_url
from category import *
# from selenium import webdriver
# driver =  webdriver.Chrome()
# driver.get("https://www.g2.com/products/notion/reviews?page=3")
from_ = int(input("from : "))
to_ = int(input("to : "))
cats = get_category()

for cat in cats[from_:to_]:
    get_products_url(  url=cat.get("url"))
    print(f"id :{cat.get('id')}")
    for sub_cat in cat.get("children"):

        get_products_url( url=sub_cat.get("url"))
        print(f"id :{sub_cat.get('id')}")
        

