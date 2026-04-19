from flask import Flask, request, jsonify
import pickle

app = Flask(__name__)

# Load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

@app.route("/")
def home():
    return "🏠 House Price Prediction API is Running!"

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    area = data["area"]
    bedrooms = data["bedrooms"]
    bathrooms = data["bathrooms"]

    prediction = model.predict([[area, bedrooms, bathrooms]])

    return jsonify({
        "predicted_price": round(prediction[0], 2)
    })

if __name__ == "__main__":
    app.run(debug=True)