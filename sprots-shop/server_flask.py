from flask import Flask, jsonify, request, session
from flask_cors import CORS
from flask import Response
import json
import os

app = Flask(__name__)
app.secret_key = "mysecretkey"
CORS(app, supports_credentials=True)

app.config['JSON_AS_ASCII'] = False
app.config['JSONIFY_PRETTYPRINT_REGULAR'] = True

# ====== Kiểm tra file products.json có tồn tại không ======
if not os.path.exists("products.json"):
    products = []
else:
    with open("products.json", "r", encoding="utf-8") as f:
        products = json.load(f)

# ====== ROUTES ======

@app.route("/", methods=["GET"])
def home():
    data = {
        "message": "Flask server đang hoạt động!",
        "available_endpoints": [
            "/api/products",
            "/api/login",
            "/api/status",
            "/api/logout",
            "/api/order"
        ]
    }
    return Response(json.dumps(data, ensure_ascii=False), content_type="application/json; charset=utf-8")


@app.route("/api/products", methods=["GET"])
def get_products():
    return jsonify(products), 200


@app.route("/api/login", methods=["POST"])
def login():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    if username == "admin" and password == "123":
        session["user"] = username
        return jsonify({"message": "Đăng nhập thành công!"}), 200
    else:
        return jsonify({"error": "Sai thông tin đăng nhập!"}), 401


@app.route("/api/status", methods=["GET"])
def status():
    if "user" in session:
        return jsonify({"logged_in": True, "user": session["user"]}), 200
    return jsonify({"logged_in": False}), 200


@app.route("/api/logout", methods=["GET"])
def logout():
    session.pop("user", None)
    return jsonify({"message": "Đã đăng xuất!"}), 200


@app.route("/api/order", methods=["POST"])
def order():
    if "user" not in session:
        return jsonify({"error": "Chưa đăng nhập!"}), 401

    data = request.get_json()
    return jsonify({
        "message": "Đơn hàng đã được ghi nhận!",
        "order": data
    }), 200


# ====== MAIN ======
if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
