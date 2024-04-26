import sqlite3
import os


def merge_databases(main_db, folder_db):
    conn = sqlite3.connect(main_db)
    db_list = os.listdir(folder_db)
    for db in db_list:
        if db.endswith(".db"):
            conn.execute(f"ATTACH DATABASE '{folder_db}/{db}' AS {db[:-3]}")
            conn.execute("BEGIN")
            for row in conn.execute(
                f"SELECT * FROM {db[:-3]}.sqlite_master WHERE type='table'"
            ):
                table_name = row[1]
                query = f"INSERT OR IGNORE INTO {table_name} SELECT * FROM {db[:-3]}.{table_name}"
                conn.execute(query)

            conn.commit()
            conn.execute(f"DETACH DATABASE {db[:-3]}")
    print("Databases merged successfully")
