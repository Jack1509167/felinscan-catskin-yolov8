# FelinScan — image Docker untuk hosting (Hugging Face Spaces, Render, Railway, VPS, dll.)
FROM python:3.11-slim

# Dependency sistem yang dibutuhkan OpenCV/ultralytics
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Banyak platform hosting menyuntikkan variabel $PORT secara otomatis
ENV PORT=7860
EXPOSE 7860

CMD gunicorn -w 2 -k gthread --threads 4 --timeout 120 -b 0.0.0.0:${PORT} app:app
