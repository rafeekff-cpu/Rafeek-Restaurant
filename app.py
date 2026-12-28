from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Menu data stored on the backend
MENU_ITEMS = [
    {"id": 1, "name": "Chicken Biryani", "rate": 180, "category": "Main Course"},
    {"id": 2, "name": "Mutton Rogan Josh", "rate": 260, "category": "Main Course"},
    {"id": 3, "name": "Butter Naan (2 pcs)", "rate": 60, "category": "Breads"},
    {"id": 4, "name": "Paneer Butter Masala", "rate": 160, "category": "Veg Special"},
    {"id": 5, "name": "Chicken 65", "rate": 140, "category": "Starters"},
    {"id": 6, "name": "Mango Lassi", "rate": 70, "category": "Beverages"}
]

# Store placed orders in memory
orders_received = []

@app.route('/')
def home():
    # Renders the frontend screen and sends the menu list to it
    return render_template('index.html', menu=MENU_ITEMS)

@app.route('/api/order', methods=['POST'])
def place_order():
    data = request.json
    dish_name = data.get('name')
    dish_rate = data.get('rate')
    
    # Save order on the backend
    order_entry = {"dish": dish_name, "rate": dish_rate}
    orders_received.append(order_entry)
    print(f"New Order Received: {order_entry}")
    
    return jsonify({
        "status": "success",
        "message": f"Order confirmed for {dish_name} (₹{dish_rate})!"
    })

if __name__ == '__main__':
    app.run(debug=True)
