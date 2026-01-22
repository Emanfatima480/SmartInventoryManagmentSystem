import psycopg2

def get_connection():
    return psycopg2.connect(
        dbname="inventory_system",
        user="postgres",
        password="0987emaan.",
        host="localhost",
        port="5432"
    )
