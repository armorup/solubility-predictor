from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np
from model import featurize


app = Flask(__name__)
CORS(app)

model = joblib.load("model.pkl")

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    smiles = data["smiles"]
    
    features = featurize(smiles)

    if features is None:
        return jsonify({"error": "Invalid SMILES"}), 400

    prediction = model.predict([features])[0]

    return jsonify({
        "prediction": float(prediction)
    })

if __name__ == '__main__':
    app.run(debug=True)
