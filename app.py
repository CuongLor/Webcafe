from flask import Flask, render_template, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "mysecretkey"  # cần cho session

# Dữ liệu menu cafe
cafes = [
    {"id": 1, "name": "Cafe Đen", "price": 20000},
    {"id": 2, "name": "Cafe Sữa", "price": 25000},
    {"id": 3, "name": "Bạc Xỉu", "price": 30000}
]

@app.route("/")
def home():
    return render_template("index.html", cafes=cafes)

@app.route("/add/<int:cafe_id>")
def add_to_cart(cafe_id):
    cart = session.get("cart", [])
    cart.append(cafe_id)
    session["cart"] = cart
    return redirect(url_for("home"))

@app.route("/cart")
def view_cart():
    cart_ids = session.get("cart", [])
    cart_items = [c for c in cafes if c["id"] in cart_ids]
    total = sum(c["price"] for c in cart_items)
    return render_template("cart.html", cart_items=cart_items, total=total)

if __name__ == "__main__":
    app.run(debug=True)
