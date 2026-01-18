from module1_schema_loader.db_connect import get_connection
from module1_schema_loader.schema_reader import read_schema

def load_schema():
    conn = get_connection()
    schema = read_schema(conn)
    conn.close()
    return schema
