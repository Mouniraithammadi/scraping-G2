import json

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

from browser import get_category, start_logined_page, progress, insert_products_url

driver = start_logined_page()
category = get_category()
urls = []
for item in category:
    # urls.append(item["url"])
    for sub_item in item["children"]:
        urls.append(sub_item["url"])
thread = input("thread ID : ")
while True:
    try:
        progres = progress(thread)

        if progres:
            index = urls.index(progres["category"])
        else:
            index = 0
        for url in urls[index:]:
            insert_products_url(driver=driver, url=url, thread_name=thread)
    except Exception as e:
        print(e)
