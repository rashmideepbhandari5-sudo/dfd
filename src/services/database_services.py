import email
import sqlite3


def connect_db(db_name="shop.db"):
    return sqlite3.connect(db_name)


def create_items_table():
    con = connect_db()
    cur = con.cursor()

    try:
        cur.execute(
            """
            CREATE TABLE items (
                item_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                price REAL NOT NULL,
                discount REAL DEFAULT 0,
                quantity INTEGER NOT NULL,
                description TEXT
            )
        """
        )
        con.commit()
        print("Items table created successfully.")
    except sqlite3.OperationalError:
        print("Items table already exists.")
    finally:
        con.close()


def create_users_table():
    try:
        with connect_db() as con:
            cur = con.cursor()
            cur.execute(
                """
                CREATE TABLE users (
                    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    fullname TEXT NOT NULL,
                    password TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE
                )
            """
            )
            print("Users table created successfully.")
    except sqlite3.OperationalError:
        print("Users table already exists.")


def create_sales_table():
    con = connect_db()
    cur = con.cursor()

    try:
        cur.execute(
            """
            CREATE TABLE sales (
                sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
                item_id INTEGER NOT NULL,
                quantity_sold INTEGER NOT NULL,
                total_price REAL NOT NULL,
                sale_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (item_id) REFERENCES items(item_id)
            )
        """
        )
        con.commit()
        print("Sales table created successfully.")
    except sqlite3.OperationalError:
        print("Sales table already exists.")
    finally:
        con.close()


def insert_into_db(table, data):
    try:
        columns = ", ".join(data.keys())
        placeholders = ", ".join(["?"] * len(data))
        query = f"INSERT INTO {table} ({columns}) VALUES ({placeholders})"

        with connect_db() as con:
            cur = con.cursor()
            cur.execute(query, tuple(data.values()))
            return {"status": "success", "message": "Data inserted successfully"}

    except sqlite3.Error as e:
        return {"status": "error", "message": str(e)}


def check_user_exists(email):
    try:
        with connect_db() as con:
            cur = con.cursor()
            cur.execute("SELECT * FROM users WHERE email = ?", (email,))
            user = cur.fetchone()
            if user:
                return True
            return False
    except sqlite3.Error as e:
        return {"status": "error", "message": str(e)}


def is_user_not_exists(email):
    try:
        with connect_db() as con:
            cur = con.cursor()
            cur.execute("SELECT * FROM users WHERE email = ?", (email,))
            user = cur.fetchone()
            if user:
                return False
            return True
    except sqlite3.Error as e:
        return {"status": "error", "message": str(e)}


def get_user_password(email):
    try:
        with connect_db() as con:
            cur = con.cursor()
            cur.execute("SELECT password FROM users WHERE email = ?", (email,))
            result = cur.fetchone()
            if result:
                return result[0]
            return None
    except sqlite3.Error as e:
        return {"status": "error", "message": str(e)}


def insert_item(formdata):
    try:
        with connect_db() as con:
            cur = con.cursor()
            cur.execute(
                """INSERT INTO items (name, category, price, discount, quantity, description)
                              VALUES (?, ?, ?, ?, ?, ?)""",
                (
                    formdata["name"],
                    formdata["category"],
                    formdata["price"],
                    formdata.get("discount", 0),
                    formdata["quantity"],
                    formdata.get("description", ""),
                ),
            )
            con.commit()
            return {"status": "success", "message": "Product inserted successfully"}
    except sqlite3.Error as e:
        return {"status": "error", "message": str(e)}


def read_item():
    try:
        with connect_db() as con:
            cur = con.cursor()
            cur.execute("""SELECT * FROM items""")
            rows = cur.fetchall()
            return {"status": "success", "data": rows}
    except sqlite3.Error as e:
        return {"status": "error", "message": str(e)}


def check_item_exist(item_name):
    """Check if an item with the given name already exists"""
    try:
        with connect_db() as con:
            cur = con.cursor()
            cur.execute("SELECT * FROM items WHERE name = ?", (item_name,))
            item = cur.fetchone()
            if item:
                return True
            return False
    except sqlite3.Error as e:
        print(f"Error: {e}")
        return False

def delete_item(itemid):
    try:
        with connect_db() as con:
            cur=con.cursor()
            cur.execute("DELETE FROM items WHERE item_id = ?",(itemid,))
            con.commit()
            return True
    except sqlite3.Error as e:
        print(f"Error: {e}")
        return False        

def update_item(item_id, discount):
    try:
        with connect_db() as con:
            cur=con.cursor()
            cur.execute("UPDATE items SET discount=? WHERE item_id=?", (float(discount), int(item_id)))
            con.commit()
            return True
    except sqlite3.Error as e:
        print(f"Error: {e}")
        return False






# database initialization
connect_db()
# table creation
create_items_table()
create_users_table()
create_sales_table()
