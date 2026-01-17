from database.db_connection import get_connection

def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products(
            product_id integer primary key autoincrement,
            name text,
            category text,
            price numeric(10,2))
               """) 
    cursor.execute("""
CREATE TABLE IF NOT EXISTS inventory(
                   product_id INTEGER PRIMARY KEY,
                   quantity INTEGER NOT NULL default 0,
                   FOREIGN KEY(product_id) REFERENCES products(product_id))""")
    conn.commit()
    conn.close()




# Orders table
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS orders(
#     order_id INTEGER PRIMARY KEY AUTOINCREMENT,
#     product_id TEXT,
#     quantity INTEGER,
#     order_date TEXT,
#     status TEXT DEFAULT 'PLACED'
# )
# """)
