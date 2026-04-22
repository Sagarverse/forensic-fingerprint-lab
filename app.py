from flask import Flask, render_template, request, jsonify
import os
import uuid
import cv2
import numpy as np

app = Flask(__name__)

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

ALLOWED_EXTS = {".png", ".jpg", ".jpeg", ".bmp", ".tiff", ".tif"}


def _is_allowed(filename: str) -> bool:
    _, ext = os.path.splitext(filename.lower())
    return ext in ALLOWED_EXTS


def extract_features(image_path: str):
    if not os.path.exists(image_path):
        raise ValueError(f"Image file does not exist at path: {image_path}")

    image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if image is None:
        raise ValueError(f"Image at path {image_path} could not be loaded.")

    image = cv2.resize(image, (128, 128))

    hog = cv2.HOGDescriptor(
        _winSize=(128, 128),
        _blockSize=(16, 16),
        _blockStride=(16, 16),
        _cellSize=(16, 16),
        _nbins=8,
    )

    features = hog.compute(image)
    return features.flatten()


def match_fingerprints(features_list):
    matching_results = []
    for i in range(len(features_list)):
        for j in range(i + 1, len(features_list)):
            distance = np.linalg.norm(features_list[i] - features_list[j])
            match = distance < 0.3
            matching_results.append({
                "pair": [i + 1, j + 1],
                "distance": float(distance),
                "match": bool(match),
            })
    return matching_results


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    if "files" not in request.files:
        return jsonify({"error": "No files provided."}), 400

    files = request.files.getlist("files")
    if len(files) != 4:
        return jsonify({"error": "Please upload exactly 4 fingerprint images."}), 400

    stored_paths = []
    for file in files:
        if not file or not file.filename:
            return jsonify({"error": "Invalid file."}), 400
        if not _is_allowed(file.filename):
            return jsonify({"error": "Unsupported file type."}), 400

        ext = os.path.splitext(file.filename)[1].lower()
        name = f"{uuid.uuid4().hex}{ext}"
        path = os.path.join(UPLOAD_DIR, name)
        file.save(path)
        stored_paths.append(path)

    try:
        features_list = [extract_features(p) for p in stored_paths]
        results = match_fingerprints(features_list)
        return jsonify({"results": results})
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500
    finally:
        for p in stored_paths:
            try:
                os.remove(p)
            except OSError:
                pass


if __name__ == "__main__":
    app.run(debug=True)
