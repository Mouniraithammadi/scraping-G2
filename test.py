from selenium import webdriver

BROWSER_PATH = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
OPTIONS = webdriver.ChromeOptions()
OPTIONS.add_argument(
    "user-data-dir=C:\\Users\\GK\\AppData\\Local\\BraveSoftware\\Brave-Browser\\User Data\\Default"
)
OPTIONS.binary_location = BROWSER_PATH
OPTIONS.add_experimental_option("detach", True)

URL = "https://www.pulselive.co.ke/news"

driver = webdriver.Chrome(options=OPTIONS)
driver.get(URL)
