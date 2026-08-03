# main.py
from fastapi import FastAPI, File, UploadFile
import tensorflow as tf
import numpy as np
from PIL import Image
import io

app = FastAPI()

# Load model & labels
interpreter = tf.lite.Interpreter(model_path="model.tflite")
interpreter.allocate_tensors()

input_details = interpreter.get_input_details()
output_details = interpreter.get_output_details()

with open("labels.txt", "r") as f:
    labels = [line.strip() for line in f.readlines()]

def predict_image(image_bytes):
    # Load image
    img = Image.open(io.BytesIO(image_bytes)).resize((224, 224))  # Change size if your model expects different
    img = np.array(img, dtype=np.float32)
    img = np.expand_dims(img, axis=0)  # Add batch dimension

    # Normalize if needed
    img = img / 255.0

    # Run inference
    interpreter.set_tensor(input_details[0]['index'], img)
    interpreter.invoke()
    output_data = interpreter.get_tensor(output_details[0]['index'])[0]

    # Get prediction
    predicted_index = np.argmax(output_data)
    confidence = float(output_data[predicted_index])

    return labels[predicted_index], confidence

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    image_bytes = await file.read()
    label, confidence = predict_image(image_bytes)

    # You can add disease treatment tips here
    treatment_tips = {
        "Tomato___Late_blight": "Remove infected leaves, use copper-based fungicide.",
        "Potato___Early_blight": "Apply chlorothalonil fungicide, ensure good drainage.",
        # Add more mapping as per your dataset
    }

    return {
        "disease": label,
        "confidence": round(confidence * 100, 2),
        "treatment": treatment_tips.get(label, "No treatment info available.")
    }
