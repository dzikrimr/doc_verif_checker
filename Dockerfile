# Gunakan base image Python
FROM python:3.11-slim

# Install dependensi sistem (tesseract + poppler untuk pdf2image)
RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    libtesseract-dev \
    poppler-utils \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements dulu (supaya cache layer lebih efisien)
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy semua source code ke container
COPY . .

# Expose port untuk FastAPI (kalau ada REST API)
EXPOSE 8000

# Jalankan background worker (bisa juga diatur lewat command override di docker-compose)
CMD ["python", "src/worker.py"]
