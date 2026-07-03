from flask import Flask, jsonify, request

app = Flask(__name__)

PRODUCTS = [{"id": i, "name": f"Product {i}"} for i in range(1, 101)]


@app.route("/api/products")
def list_products():
    page = max(int(request.args.get("page", 1)), 1)
    per_page = min(int(request.args.get("per_page", 20)), 100)
    start = (page - 1) * per_page
    items = PRODUCTS[start : start + per_page]
    return jsonify(
        {"items": items, "page": page, "per_page": per_page, "total": len(PRODUCTS)}
    )


if __name__ == "__main__":
    app.run()
