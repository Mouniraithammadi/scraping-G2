from cloudscraper import create_scraper
from faker import Faker
faker = Faker()
cookies = {
'datadome':'PDjmdpdLQN6tLjNaZpZdL2yZ1BSMkMfSO5H_QM1k9auTgyG_mIZt_BR~BgJcm~Ujxk5R67n8KRVN6RpbQl2QmSDK9OvahX6t9MQrF_33fRe5P4XHlof_qB~rOc2JjsjC',
'sp':'dbdd494c-3e5b-43f9-89c0-8bdc9133726a',
'_g2_session_id':'e8b42ddcae28c7f2cc9cc1ab3d9490ee',
'__cf_bm':'ud4e2tfW1fHj00ABlxJi73kGonbcl30DaUGFgJjKTNk-1714131311-1.0.1.1-NDiMaqB9C_1HW23x0wC3epf4inYH2L0tl8g.nGWQDkj5t48wGtPgGiurpaPWe4IcigrQ6hkKZRI4_zzvMc7XQQ',
'AWSALBCORS':"4davIWZZBUuwi6palh1Qcp5Vhl/ukLFT69a0OsZ8SPgpWYcwzh8P8vmFi+iumqDt4nPW14eVUhU12btXddaYdeSnzobii/R0lHkzUDeTYp8zTwJMd+wemXnBHObp",
'_sp_id.6c8b':'88287ddb-ccee-43bd-9cb1-7c65939b5885.1714062466.7.1714131312.1714097097.4ecc6564-72b5-49d7-8a07-41e229e724b2.08a9be21-8182-47f5-a5d7-1d8e97856a74.883843b8-e527-4b77-af0c-15054628a27c.1714129786878.16',
"_sp_ses.6c8b":'*',
'amplitude_session':"1714129788098",
'cf_clearance':'PS7WA9HpXZIErnOZmhbjC5MoyZQBZvG7oVuyIhXoXpk-1714097094-1.0.1.1-zTzIX1r6CcF_SvOyEcP1kykZqgUJmFgvAUe4QyBpY_qYgBDS71atRleTWz4Uwd6GPi82pgRB42GCA.q2UKTmcA',
'events_distinct_id':'a4ae10c8-efea-4872-87d2-22126e9e9334'
}
user_agent = faker.firefox()
print(user_agent)
headers = {
    # Add any additional headers needed (optional)
    "User-Agent": user_agent # Example user agent header
}

<<<<<<< HEAD
=======
# Create a Cloudscraper instance
>>>>>>> ac0201ae81ee11fa9e8dea389e63df0b544c234b
scraper = create_scraper()

<<<<<<< HEAD
print(response)

if response.status_code == 200:
    content = response.text
    open("test.html", "w").write(content)
    print(content)
else:
    print(0)

=======
# Make a GET request with cookies
url = "https://www.g2.com"
response = scraper.get(url, cookies=cookies)

if response.status_code == 200:
    content = response.text
    print(content)
>>>>>>> ac0201ae81ee11fa9e8dea389e63df0b544c234b
