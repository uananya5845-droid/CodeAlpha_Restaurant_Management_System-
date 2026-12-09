from flask import Flask, render_template, request, redirect, url_for
from database import create_tables, get_menu, add_item, delete_item, get_orders, add_order, update_order_status

app = Flask(__name__)
create_tables()

@app.route("/")
def home():
    menu_items = get_menu()
    orders = get_orders()
    return render_template("index.html", menu_items=menu_items, orders=orders)

@app.route("/add-item", methods=["POST"])
def add_menu_item():
    name = request.form["name"]
    price = request.form["price"]
    if name.strip() and price:
        add_item(name, price)
    return redirect(url_for("home"))

@app.route("/delete-item/<int:item_id>")
def remove_menu_item(item_id):
    delete_item(item_id)
    return redirect(url_for("home"))

@app.route("/place-order", methods=["POST"])
def place_order():
    customer = request.form["customer"]
    item_id = request.form["item_id"]
    if customer.strip() and item_id:
        add_order(customer, item_id)
    return redirect(url_for("home"))

@app.route("/update-status/<int:order_id>", methods=["POST"])
def change_status(order_id):
    status = request.form["status"]
    update_order_status(order_id, status)
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
