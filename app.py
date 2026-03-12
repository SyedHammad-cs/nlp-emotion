# app.py
import os
from flask import Flask, request, jsonify, render_template, send_from_directory
import torch
from transformers import DistilBertTokenizerFast, DistilBertForSequenceClassification

# ----- CONFIG -----
MODEL_DIR = os.path.join("model", "final_distilbert_emotion")  # ensure model here
PDF_PATH = "C:/Users/syedh/Desktop/nlp.pdf"  # your uploaded project PDF (already in the environment)

# device
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Flask app
app = Flask(__name__, static_folder="static", template_folder="templates")

# ----- LOAD MODEL & TOKENIZER (once on startup) -----
print("Loading model from:", MODEL_DIR)
tokenizer = DistilBertTokenizerFast.from_pretrained(MODEL_DIR)
model = DistilBertForSequenceClassification.from_pretrained(MODEL_DIR)
model.to(device)
model.eval()

# Label mapping (must match training)
LABELS = {
    0: "joy",
    1: "anger",
    2: "sadness",
    3: "fear",
    4: "surprise",
    5: "love"
}

def predict_text(text, top_k=3):
    # tokenize and move to device
    inputs = tokenizer(text,
                       truncation=True,
                       padding=True,
                       return_tensors="pt",
                       max_length=128)
    inputs = {k: v.to(device) for k, v in inputs.items()}

    with torch.no_grad():
        outputs = model(**inputs)
        logits = outputs.logits[0].cpu()
        probs = torch.softmax(logits, dim=0).numpy()

    top_idx = probs.argsort()[::-1][:top_k]
    results = [{"label": LABELS[int(i)], "score": float(probs[int(i)])} for i in top_idx]
    return results

# ----- ROUTES -----
@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json(force=True)
        text = data.get("text", "").strip()
        if not text:
            return jsonify({"error": "No text provided"}), 400
        preds = predict_text(text, top_k=3)
        return jsonify({"text": text, "predictions": preds})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/report", methods=["GET"])
def serve_report():
    # Serve the uploaded PDF from the known path if present
    if os.path.exists(PDF_PATH):
        directory, filename = os.path.split(PDF_PATH)
        return send_from_directory(directory, filename)
    return "Report not found on server.", 404

# Static file serving fallback (if you want direct access)
@app.route('/static/<path:filename>')
def static_files(filename):
    return send_from_directory(app.static_folder, filename)

if __name__ == "__main__":
    # Use 0.0.0.0 if you want external access on your local network
    app.run(host="0.0.0.0", port=7860, debug=True)
