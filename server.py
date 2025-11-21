from flask import Flask, jsonify
from flask import request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

counter = 0  # глобальная переменная

@app.get("/counter")
def get_counter():
    return jsonify({"value": counter})

@app.post("/counter")
def inc_counter():
    global counter
    counter += 1
    return jsonify({"value": counter})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
