# -*- coding: utf-8 -*-
"""
FelinScan - Deteksi Penyakit Kulit Kucing dengan YOLOv8
Aplikasi web Flask yang memuat model best.pt dan menjalankan
deteksi objek pada gambar yang diunggah pengguna.
"""
import os
import uuid
import time
from datetime import datetime

from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename

from disease_data import DISEASES, DISEASE_ORDER

APP_ROOT = os.path.dirname(os.path.abspath(__file__))
UPLOAD_DIR = os.path.join(APP_ROOT, "static", "uploads")
RESULT_DIR = os.path.join(APP_ROOT, "static", "results")
MODEL_PATH = os.path.join(APP_ROOT, "best.pt")
ALLOWED_EXT = {"png", "jpg", "jpeg", "webp", "bmp"}

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(RESULT_DIR, exist_ok=True)

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024  # 16 MB
app.secret_key = "felinscan-secret-key-change-in-production"

# ---------------------------------------------------------------------------
# Lazy-load model supaya server tetap ringan saat start dan hanya memuat
# model sekali saja (di-cache di memori proses).
# ---------------------------------------------------------------------------
_model = None


def get_model():
    global _model
    if _model is None:
        from ultralytics import YOLO
        _model = YOLO(MODEL_PATH)
    return _model


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXT


@app.route("/")
def beranda():
    return render_template("index.html", diseases=DISEASES, order=DISEASE_ORDER)


@app.route("/tentang")
def tentang():
    return render_template("about.html", diseases=DISEASES, order=DISEASE_ORDER)


@app.route("/fitur", methods=["GET", "POST"])
def fitur():
    if request.method == "GET":
        return render_template(
            "feature.html", diseases=DISEASES, order=DISEASE_ORDER, result=None
        )

    # ---- POST: proses upload & deteksi ----
    file = request.files.get("image")
    conf_threshold = float(request.form.get("confidence", 0.25))

    if not file or file.filename == "":
        flash("Silakan pilih gambar kucing terlebih dahulu.", "error")
        return redirect(url_for("fitur"))

    if not allowed_file(file.filename):
        flash("Format file tidak didukung. Gunakan JPG, PNG, atau WEBP.", "error")
        return redirect(url_for("fitur"))

    # simpan file upload dengan nama unik
    ext = file.filename.rsplit(".", 1)[1].lower()
    uid = uuid.uuid4().hex[:10]
    original_name = secure_filename(f"{uid}_input.{ext}")
    input_path = os.path.join(UPLOAD_DIR, original_name)
    file.save(input_path)

    # jalankan inferensi
    start = time.time()
    model = get_model()
    predictions = model.predict(
        source=input_path,
        conf=conf_threshold,
        imgsz=640,
        verbose=False,
    )
    elapsed = round(time.time() - start, 2)

    pred = predictions[0]
    result_filename = f"{uid}_result.jpg"
    result_path = os.path.join(RESULT_DIR, result_filename)
    pred.save(filename=result_path)

    detections = []
    names = pred.names
    if pred.boxes is not None:
        for box in pred.boxes:
            cls_id = int(box.cls[0])
            cls_name = names[cls_id]
            confidence = float(box.conf[0])
            info = DISEASES.get(cls_name, {})
            detections.append(
                {
                    "class_name": cls_name,
                    "label": info.get("label", cls_name),
                    "confidence": round(confidence * 100, 1),
                    "info": info,
                }
            )

    # urutkan berdasarkan confidence tertinggi
    detections.sort(key=lambda d: d["confidence"], reverse=True)

    result = {
        "input_image": f"uploads/{original_name}",
        "result_image": f"results/{result_filename}",
        "detections": detections,
        "elapsed": elapsed,
        "count": len(detections),
        "timestamp": datetime.now().strftime("%d %b %Y, %H:%M"),
    }

    return render_template(
        "feature.html", diseases=DISEASES, order=DISEASE_ORDER, result=result
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host="0.0.0.0", port=port)
