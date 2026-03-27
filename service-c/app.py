from flask import Flask, request, jsonify
import mysql.connector
import os

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        user="root",
        password="root",
        database="ecommerce"
    )

@app.route("/")
def home():
    return jsonify({"message": "Welcome to Mini E-Commerce API! System is running."})

@app.route("/api/promo")
def apply_promo():
    code = request.args.get("code", "").upper()
    total_price = float(request.args.get("price", 0))
    
    discount_rate = 0.0
    status_msg = "No promo applied"
    
    if code:
        try:
            conn = get_db_connection()
            cursor = conn.cursor(dictionary=True)
            
            # Mencari promo di database yang statusnya masih aktif
            cursor.execute("SELECT discount_rate FROM promos WHERE code = %s AND is_active = TRUE", (code,))
            promo = cursor.fetchone()
            conn.close()
            
            if promo:
                discount_rate = float(promo['discount_rate'])
                status_msg = "Promo applied successfully"
            else:
                status_msg = "Invalid or inactive promo code"
                
        except Exception as e:
            status_msg = f"Database error: {str(e)}"
            
    discount_amount = total_price * discount_rate
    
    return jsonify({
        "promo_code": code,
        "status": status_msg,
        "discount_rate": discount_rate,
        "discount_amount": discount_amount,
        "final_price_after_promo": total_price - discount_amount
    })

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=80)