DB_PATH = "ecommerce.db"

def set_db(path):
    global DB_PATH
    DB_PATH = path

def get_db():
    return DB_PATH