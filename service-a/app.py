from flask import Flask, jsonify, request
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

@app.route("/api/products/<int:id>")
def get_product(id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM products WHERE id = %s", (id,))
    product = cursor.fetchone()
    conn.close()
    
    if not product:
        return jsonify({"error": "Product not found"}), 404
        
    # Pengecekan Stok
    if product['stock'] <= 0:
        product['status'] = 'Out of Stock'
    else:
        product['status'] = 'Available'
        
    return jsonify(product)

@app.route("/api/products")
def list_products():
    # Filtering berdasarkan kategori
    category = request.args.get('category')
    
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    if category:
        cursor.execute("SELECT * FROM products WHERE category = %s", (category,))
    else:
        cursor.execute("SELECT * FROM products")
        
    products = cursor.fetchall()
    conn.close()
    return jsonify(products)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=80)