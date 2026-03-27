from flask import Flask, request, jsonify

app = Flask(__name__)

# Hardcoded promo codes for simplicity
PROMOS = {
    "DISCOUNT10": 0.10, # 10% off
    "DISCOUNT50": 0.50, # 50% off
}

@app.route("/api/promo")
def apply_promo():
    code = request.args.get("code", "").upper()
    total_price = float(request.args.get("price", 0))
    
    discount_rate = PROMOS.get(code, 0.0)
    discount_amount = total_price * discount_rate
    
    return jsonify({
        "promo_code": code,
        "discount_rate": discount_rate,
        "discount_amount": discount_amount,
        "final_price_after_promo": total_price - discount_amount
    })

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=80)