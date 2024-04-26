import sqlite3


class DB:
    def __init__(self, db_name):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS Category (
                category_ID INTEGER PRIMARY KEY,
                Category_Name VARCHAR,
                Parent_Category_ID INTEGER,
                Slug VARCHAR
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS Product (
                Product_ID INTEGER PRIMARY KEY,
                Product_Name VARCHAR,
                Slug VARCHAR,
                Description TEXT,
                Rating_Score REAL,
                Rating_Count INTEGER,
                Website_URL VARCHAR,
                Twitter_URL VARCHAR,
                Linkdin_URL VARCHAR
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS ProductCategory (
                Product_ID INTEGER,
                Category_ID INTEGER,
                FOREIGN KEY (Product_ID) REFERENCES Product(Product_ID),
                FOREIGN KEY (Category_ID) REFERENCES Category(category_ID),
                PRIMARY KEY (Product_ID, Category_ID)
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS Review (
                Review_ID INTEGER PRIMARY KEY,
                User VARCHAR,
                Content TEXT,
                Rating REAL,
                Product_ID INTEGER,
                FOREIGN KEY (Product_ID) REFERENCES Product(Product_ID)
            )
        """)

    def add_category(self, category_name, parent_category_id, slug):
        self.cursor.execute(
            """
            INSERT INTO Category (Category_Name, Parent_Category_ID, Slug)
            VALUES (?, ?, ?)
        """,
            (category_name, parent_category_id, slug),
        )
        self.conn.commit()

    def add_product(
        self,
        product_name,
        slug,
        description,
        rating_score,
        rating_count,
        website_url,
        twitter_url,
        linkdin_url,
    ):
        self.cursor.execute(
            """
            INSERT INTO Product (Product_Name, Slug, Description, Rating_Score, Rating_Count, Website_URL, Twitter_URL, Linkdin_URL)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
            (
                product_name,
                slug,
                description,
                rating_score,
                rating_count,
                website_url,
                twitter_url,
                linkdin_url,
            ),
        )

    def add_product_category(self, product_id, category_id):
        self.cursor.execute(
            """
            INSERT INTO ProductCategory (Product_ID, Category_ID)
            VALUES (?, ?)
        """,
            (product_id, category_id),
        )
        self.conn.commit()

    def add_review(self, user, content, rating, product_id):
        self.cursor.execute(
            """
            INSERT INTO Review (User, Content, Rating, Product_ID)
            VALUES (?, ?, ?, ?)
        """,
            (user, content, rating, product_id),
        )
        self.conn.commit()

    def get_product(self, product_id):
        self.cursor.execute(
            """
            SELECT * FROM Product WHERE Product_ID = ?
        """,
            (product_id,),
        )
        return self.cursor.fetchone()

    def get_category(self, category_id):
        self.cursor.execute(
            """
            SELECT * FROM Category WHERE Category_ID = ?
        """,
            (category_id,),
        )
        return self.cursor.fetchone()

    def get_review(self, review_id):
        self.cursor.execute(
            """
            SELECT * FROM Review WHERE Review_ID = ?
        """,
            (review_id,),
        )
        return self.cursor.fetchone()

    def get_product_reviews(self, product_id):
        self.cursor.execute(
            """
            SELECT * FROM Review WHERE Product_ID = ?
        """,
            (product_id,),
        )
        return self.cursor.fetchall()

    def get_product_categories(self, product_id):
        self.cursor.execute(
            """
            SELECT * FROM ProductCategory WHERE Product_ID = ?
        """,
            (product_id,),
        )
        return self.cursor.fetchall()

    def get_all_products(self):
        self.cursor.execute(
            """
            SELECT * FROM Product
        """
        )
        return self.cursor.fetchall()

    def get_all_categories(self):
        self.cursor.execute(
            """
            SELECT * FROM Category
        """
        )
        return self.cursor.fetchall()

    def get_all_reviews(self):
        self.cursor.execute(
            """
            SELECT * FROM Review
        """
        )
        return self.cursor.fetchall()

    def get_Cursor(self):
        return self.cursor
