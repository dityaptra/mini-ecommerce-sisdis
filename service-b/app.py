from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "Welcome to Mini E-Commerce API! System is running."})

@app.route("/api/shipping")
def calculate_shipping():
    weight = float(request.args.get("weight", 0))
    destination = request.args.get("destination", "local").lower()
    speed = request.args.get("speed", "standard").lower()
    
    # Base cost berdasarkan berat
    base_cost = weight * 5
    
    # Berdasarkan Tujuan (Local vs International)
    multiplier = 1.0
    if destination == "international":
        multiplier = 3.0 # Luar negeri 3x lipat lebih mahal
    
    # Berdasarkan Kecepatan (Standard vs Express)
    speed_fee = 0
    if speed == "express":
        speed_fee = 15.0 # Tambahan flat rate untuk layanan kilat
        
    final_cost = (base_cost * multiplier) + speed_fee
    
    return jsonify({
        "weight": weight,
        "destination": destination,
        "speed": speed,
        "cost": final_cost
    })

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=80)