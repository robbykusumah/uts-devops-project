# 1. Base Image: Kita mulai dari OS Linux + Python 3.9
FROM python:3.9-slim

# 2. Set Working Directory: Membuat folder /app di dalam container
WORKDIR /app

# 3. Copy file dependensi & install
# (Kita pisah agar Docker bisa cache, jadi lebih cepat)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy sisa kode aplikasi ke dalam folder /app
COPY . .

# 5. Perintah untuk menjalankan aplikasi saat container startup
CMD ["python", "app.py"]