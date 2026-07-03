from flask import Flask, jsonify, request

app = Flask(__name__)

PRODUCTS = [{"id": i, "name": f"Product {i}"} for i in range(1, 101)]


@app.route("/api/products")
def list_products():
    per_page = min(int(request.args.get("per_page", 20)), 100)
    cursor = int(request.args.get("cursor", 0))
    items = [p for p in PRODUCTS if p["id"] > cursor][:per_page]
    next_cursor = items[-1]["id"] if len(items) == per_page else None
    return jsonify({"items": items, "next_cursor": next_cursor, "per_page": per_page})


if __name__ == "__main__":
    app.run()
