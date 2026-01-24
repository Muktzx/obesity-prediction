from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd
import firebase_admin
from firebase_admin import credentials, firestore
from datetime import datetime
import os
import json

app = Flask(__name__)
CORS(app)

# load model
model = joblib.load("naive_bayes_pipeline.pkl")

# Initialize Firebase
# Cek apakah ada environment variable (untuk production)
if os.environ.get("FIREBASE_CREDENTIALS"):
    cred_dict = json.loads(os.environ.get("FIREBASE_CREDENTIALS"))
    cred = credentials.Certificate(cred_dict)
else:
    # Local development - pakai file
    cred = credentials.Certificate("firebase-key.json")

firebase_admin.initialize_app(cred)
db = firestore.client()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/riwayat")
def riwayat():
    return render_template("riwayat.html")

@app.route("/hasil")
def hasil():
    return render_template("hasil.html")

@app.route("/riwayat-prediksi")
def riwayat_prediksi():
    return render_template("riwayat_prediksi.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    print("Received data:", data)  # Debug
    df = pd.DataFrame([data])
    prediction = model.predict(df)[0]
    print("Prediction:", prediction)  # Debug
    
    # Simpan data ke Firebase
    try:
        doc_data = {
            "input_data": data,
            "prediction": prediction,
            "timestamp": datetime.now()
        }
        db.collection("predictions").add(doc_data)
        print("Data saved to Firebase")
    except Exception as e:
        print(f"Error saving to Firebase: {e}")
    
    return jsonify({"hasil": prediction})

@app.route("/api/riwayat", methods=["GET"])
def get_riwayat():
    """Mengambil semua riwayat prediksi dari Firebase"""
    try:
        predictions_ref = db.collection("predictions").order_by("timestamp", direction=firestore.Query.DESCENDING).limit(50)
        docs = predictions_ref.stream()
        
        riwayat = []
        for doc in docs:
            data = doc.to_dict()
            data["id"] = doc.id
            # Convert timestamp ke string untuk JSON
            if data.get("timestamp"):
                data["timestamp"] = data["timestamp"].strftime("%Y-%m-%d %H:%M:%S")
            riwayat.append(data)
        
        return jsonify({"success": True, "data": riwayat})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
 