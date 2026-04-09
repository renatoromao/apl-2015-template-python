from flask import Flask, request, jsonify
from services.database import DatabaseService
from services.storage import StorageService

app = Flask(__name__)

db = DatabaseService()
storage = StorageService()


@app.route("/")
def index():
    return "Secret Scan Lab API is running"


@app.route("/products", methods=["GET"])
def get_products():
    products = db.get_products()
    return jsonify(products)


@app.route("/products", methods=["POST"])
def add_product():
    data = request.get_json()
    db.add_product(data["name"], data["price"], data["category"])
    return jsonify(data), 201


@app.route("/upload", methods=["POST"])
def upload_file():
    file = request.files["file"]
    url = storage.upload_file(file.filename, file.read())
    return jsonify({"url": url})


@app.route("/files", methods=["GET"])
def list_files():
    files = storage.list_files()
    return jsonify(files)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
