import sqlite3



db_name="inventory.db"


def get_connection():
    conn= sqlite3.connect(db_name)

    conn.row_factory=sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn