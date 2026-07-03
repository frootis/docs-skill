from flask import Flask, jsonify

app = Flask(__name__)

PRODUCTS = [{"id": i, "name": f"Product {i}"} for i in range(1, 101)]


@app.route("/api/products")
def list_products():
    return jsonify(PRODUCTS)


if __name__ == "__main__":
    app.run()
