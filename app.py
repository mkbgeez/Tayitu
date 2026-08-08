from flask import Flask, render_template, jsonify, request
import json

app = Flask(__name__)

food_menu = [
    {
        "id": 1,
        "name": "ዶሮ ወጥ",
        "price": 3
    },
    {
        "id": 2,
        "name": "ቴስቲ ሶያ",
        "price": 3
    },
    {
        "id": 3,
        "name": "ሽሮ",
        "price": 3
    },
    {
        "id": 4,
        "name": "ክክ",
        "price": 1
    },
    {
        "id": 5,
        "name": "ቋንጣ ፍርፍር",
        "price": 3
    },
    {
        "id": 6,
        "name": "ሸክላ ጥብስ",
        "price": 3
    },
    {
        "id": 7,
        "name": "በየ አይነቱ",
        "price": 3
    },
    {
        "id": 8,
        "name": "ክትፎ",
        "price": 3
    },
    {
        "id": 9,
        "name": "ጠጅ",
        "price": 3
    },
    {
        "id": 10,
        "name": "ጠላ",
        "price": 3
    },
    {
        "id": 11,
        "name": "ሃበሻ ቢራ",
        "price": 3
    },
    {
        "id": 12,
        "name": "ቡና",
        "price": 3
    },
    ]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/menu", methods=["GET"])
def get_menu():
    return jsonify(food_menu)


@app.route("/api/orders", methods=["POST"])
def create_order():
    order = request.get_json()

    if not order:
        return jsonify({
            "error": "No order data received"
        }), 400

    try:
        with open("orders.json", "r", encoding="utf-8") as file:
            orders = json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        orders = []

    orders.append(order)

    json_data = json.dumps(
        orders,
        ensure_ascii=False,
        indent=4
    )

    with open("orders.json", "w", encoding="utf-8") as file:
        file.write(json_data)

    return jsonify({
        "message": "Order saved successfully",
        "order": order
    }), 201


@app.route("/api/orders", methods=["GET"])
def get_orders():

    try:
        with open("orders.json", "r", encoding="utf-8") as file:
            orders = json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        orders = []

    return jsonify(orders)


if __name__ == "__main__":
    app.run(debug=True)