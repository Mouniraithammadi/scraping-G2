from playwright.sync_api import Playwright, sync_playwright, expect
import time
print("playwright = sync_playwright().start()")

LOGIN2 = "#login-modal > div.modal-dialog > div > div.modal-body.signup-container > div > div > div.text-center > div:nth-child(1) > div > div:nth-child(3) > div > a > div > span"
LOGIN1 = "#nav > li:nth-child(7) > a"
# print("goto1")
def start_logined_page():
    playwright = sync_playwright().start()
    context = playwright.firefox.launch_persistent_context('profile', headless=False )
    # print("page = context.new_page()")
    page = context.pages[0]
    page.goto('https://www.g2.com', timeout=60000)
    time.sleep(2)
    page.evaluate(f'document.querySelector("{LOGIN1}").click()')
    time.sleep(2)
    page.evaluate(f'document.querySelector("{LOGIN2}").click()')
    time.sleep(2)
    
    return page


def create_profile():
    playwright = sync_playwright().start()
    context = playwright.firefox.launch_persistent_context('profile', headless=False )
    # print("page = context.new_page()")
    page = context.pages[0]
    page.goto('https://www.g2.com', timeout=60000)
    input("Type anything when you finish the login via google : ")
    driver.goto("https://www.g2.com/categories/crm")
    context.close()
    page.close()
    
if __name__ == "__main__":
    driver = start_logined_page()
    driver.goto("https://www.g2.com/categories/crm")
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

    # data = driver.evaluate(js)
    time.sleep(3)
    # print(data)
    open("try.html" , "w" , encoding="utf-8").write(str(driver.content()))
    # print(type(data))?
    input("sdvf")