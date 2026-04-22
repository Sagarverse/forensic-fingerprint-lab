# 🔬 Fingerprint Forensic Analyzer

A  web application for fingerprint analysis and matching. Upload up to 4 fingerprint images, and the app will extract unique features using advanced computer vision (HOG descriptors) and compare them for forensic similarity. Instantly see which fingerprints match, complete with similarity scores and visual feedback.

## Features
- Upload and analyze up to 4 fingerprint images
- Forensic-grade feature extraction (HOG)
- Pairwise fingerprint comparison with similarity scoring
- Clean, intuitive web interface
- Results displayed instantly for rapid forensic review

## Tech Stack
- Python, Flask
- OpenCV, NumPy
- HTML, CSS, JavaScript

---

**For forensic research, education, and demonstration purposes only. Not for real-world law enforcement use.**

# Fingerprint Studio

## Overview
Fingerprint Studio is a minimalist web app that compares four fingerprint images and reports pairwise matches. It uses classic feature extraction and distance-based matching.

## How it works
1. **Upload 4 images** on the home screen.
2. **Feature extraction**: each image is converted to grayscale and resized to 128×128.
3. **HOG descriptor** (Histogram of Oriented Gradients) is computed using OpenCV’s `HOGDescriptor`.
4. **Pairwise comparison**: all pairs are compared with **L2 (Euclidean) distance**.
5. **Match decision**: a pair is considered a match if `distance < 0.3`.

## Algorithms used
- **HOG (Histogram of Oriented Gradients)** for texture/edge feature extraction.
- **Euclidean distance** for similarity.
- **Thresholding** to convert distance to match / no match.

## Main code path
- Backend entry point: [app.py](app.py)
- Frontend UI: [templates/index.html](templates/index.html)
- Styling: [static/css/style.css](static/css/style.css)
- Client logic: [static/js/app.js](static/js/app.js)

## Running the app
1. Create and activate a virtual environment.
2. Install dependencies from `requirements.txt`.
3. Start the server and open http://127.0.0.1:5000.

## Notes
- The current matcher is a **baseline**. For production-grade fingerprint recognition, use minutiae-based matching and domain-specific preprocessing.
- You can tune the match threshold in `match_fingerprints()` inside [app.py](app.py).
