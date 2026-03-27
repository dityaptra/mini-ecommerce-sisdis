from flask import Flask, jsonify, request
import requests
import os

app = Flask(__name__)

SERVICE_A_URL = os.environ.get("SERVICE_A_URL", "http://localhost:8081/api/products")
SERVICE_B_URL = os.environ.get("SERVICE_B_URL", "http://localhost:8082/api/shipping")
SERVICE_C_URL = os.environ.get("SERVICE_C_URL", "http://localhost:8083/api/promo")

@app.route("/")
def home():
    return jsonify({"message": "Welcome to Mini E-Commerce API! System is running."})

@app.route("/checkout/<int:product_id>")
def checkout(product_id):
    # Ambil parameter opsional dari URL web
    destination = request.args.get("destination", "local")
    speed = request.args.get("speed", "standard")
    promo_code = request.args.get("promo_code", "")

    # Panggil Service A (Database)
    product_resp = requests.get(f"{SERVICE_A_URL}/{product_id}")
    if product_resp.status_code == 404:
        return jsonify({"error": "Product not found"}), 404
    product = product_resp.json()

    # Panggil Service B (Shipping dengan Variasi)
    shipping = requests.get(SERVICE_B_URL, params={
        "weight": product["weight"],
        "destination": destination,
        "speed": speed
    }).json()

    # Panggil Service C (Promo - BONUS)
    promo = requests.get(SERVICE_C_URL, params={
        "code": promo_code,
        "price": product["price"]
    }).json()

    # Hitung total akhir
    price_after_discount = promo["final_price_after_promo"]
    grand_total = price_after_discount + shipping["cost"]

    return jsonify({
        "order_summary": {
            "product_details": product,
            "shipping_details": shipping,
            "promo_applied": promo
        },
        "billing": {
            "original_price": float(product["price"]),
            "discount": promo["discount_amount"],
            "shipping_fee": shipping["cost"],
            "grand_total": grand_total
        }
    })

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=80)