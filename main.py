from browser import insert_products_url , start_logined_page 
driver = start_logined_page()
insert_products_url(driver=driver, url="https://www.g2.com/categories/crm" , thread_name="test")