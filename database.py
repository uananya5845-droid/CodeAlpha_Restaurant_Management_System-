import sqlite3

DATABASE_NAME = "restaurant.db"

def connect_db():
    return sqlite3.connect(DATABASE_NAME)

def create_tables():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS menu (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer TEXT NOT NULL,
            item_id INTEGER NOT NULL,
            status TEXT DEFAULT 'Pending',
            FOREIGN KEY (item_id) REFERENCES menu(id)
        )
    """)

    connection.commit()
    connection.close()

def get_menu():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM menu ORDER BY id DESC")
    items = cursor.fetchall()
    connection.close()
    return items

def add_item(name, price):
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("INSERT INTO menu (name, price) VALUES (?, ?)", (name, float(price)))
    connection.commit()
    connection.close()

def delete_item(item_id):
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM menu WHERE id = ?", (item_id,))
    connection.commit()
    connection.close()

def add_order(customer, item_id):
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("INSERT INTO orders (customer, item_id) VALUES (?, ?)", (customer, int(item_id)))
    connection.commit()
    connection.close()

def get_orders():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("""
        SELECT orders.id, orders.customer, menu.name, menu.price, orders.status
        FROM orders
        JOIN menu ON orders.item_id = menu.id
        ORDER BY orders.id DESC
    """)
    orders = cursor.fetchall()
    connection.close()
    return orders

def update_order_status(order_id, status):
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("UPDATE orders SET status = ? WHERE id = ?", (status, order_id))
    connection.commit()
    connection.close()
