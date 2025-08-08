from flask import Flask, request, jsonify
from flask_cors import CORS
from pyzbar.pyzbar import decode
from PIL import Image
import io
import re
import joblib

app = Flask(__name__)
CORS(app)

# Load model and vectorizer
model = joblib.load('upi_model.pkl')
vectorizer = joblib.load('upi_vectorizer.pkl')

@app.route('/scan', methods=['POST'])
def scan_qr():
    if 'qr' not in request.files:
        return jsonify({'message': 'No file uploaded.'}), 400

    file = request.files['qr']
    try:
        image = Image.open(io.BytesIO(file.read()))
        decoded_objs = decode(image)

        if not decoded_objs:
            return jsonify({'message': 'Could not read QR code.'})

        qr_data = decoded_objs[0].data.decode('utf-8')
        print("QR Data:", qr_data)

        # Extract UPI ID
        match = re.search(r'pa=([^&]+)', qr_data)
        upi_id = match.group(1) if match else None

        if not upi_id:
            return jsonify({'message': 'UPI ID not found in QR.'})

        # Predict using ML model
        X_test = vectorizer.transform([upi_id])
        prediction = model.predict(X_test)[0]

        is_fraud = bool(prediction)
        return jsonify({
            'upiId': upi_id,
            'isFraud': is_fraud,
            'message': '⚠ Fraudulent UPI ID detected!' if is_fraud else '✅ UPI ID is safe.'
        })

    except Exception as e:
        print("Error:", e)
        return jsonify({'message': 'Error processing QR code.'}), 500

if __name__ == '__main__':
    app.run(port=5000, debug=True)
