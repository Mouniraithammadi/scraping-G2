from cloudscraper import create_scraper

scraper = create_scraper()
url = "https://www.g2.com/products/notion/reviews?page=3"  # Replace with the actual URL
response = scraper.get(url)

print(response)

if response.status_code == 200:
    content = response.text
    open("test.html", "w").write(content)
    print(content)
else:
    print(0)

