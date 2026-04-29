import sqlite3
import time

def connect_db(db_path):
    for i in range(5):
        try:
            conn = sqlite3.connect(
                db_path,
                timeout=30,
                check_same_thread=False
            )

            cursor = conn.cursor()
            conn.execute("PRAGMA synchronous=NORMAL;")
            conn.execute("PRAGMA busy_timeout = 30000;")

            return conn, cursor

        except sqlite3.OperationalError:
            print(f"DB locked... retry {i+1}")
            time.sleep(2)

    raise Exception("Could not connect to DB (locked)")


def add_columns(cursor, conn):
    try:
        cursor.execute("ALTER TABLE acts ADD COLUMN embedding BLOB")
    except:
        pass

    try:
        cursor.execute("ALTER TABLE acts ADD COLUMN embedding_model_name TEXT")
    except:
        pass

    try:
        cursor.execute("ALTER TABLE judgements ADD COLUMN embedding_new BLOB")
    except:
        pass

    try:
        cursor.execute("ALTER TABLE judgements ADD COLUMN embedding_model_name TEXT")
    except:
        pass

    conn.commit()