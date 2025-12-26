from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "ML Server is Running"

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    user_id = data.get("user_id")

    return jsonify({
        "status": "success",
        "user_id": user_id,
        "result": "At Risk",
        "confidence": 0.62
    })

if __name__ == "__main__":
    app.run()
