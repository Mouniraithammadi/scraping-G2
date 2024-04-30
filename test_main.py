from browser_base import create_profile
from db.db import DB
from db.utils import merge_databases

# test_db = DB("./db/dbFiles/test.db")  # test
# test_db.add_category("Test Category", 1, "test-category")
# test_db.add_product(
#     "Test Product",
#     "test-product",
#     "This is a test product",
#     4.5,
#     100,
#     "https://test.com",
#     "https://twitter.com",
#     "https://linkdin.com",
# )
# test_db.add_product_category(1, 1)
# test_db.add_review("Test User", "This is a test review", 4.5, 1)
# test_db.add_review("Test User", "This is a test review", 4.5, 1)
#
# print(test_db.get_all_products())
# print(test_db.get_all_reviews())
#
# main_db = DB("main.db")  # main
#
# merge_databases("main.db", "./db/dbFiles")
#
# print(main_db.get_all_products())
create_profile()
