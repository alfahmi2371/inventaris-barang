# Menggunakan base image Python
FROM python:3.13-slim

# Konfigurasi lingkungan Python
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Menentukan direktori kerja container
WORKDIR /app

# Menyalin daftar dependensi
COPY requirements.txt .

# Menginstal dependensi Python
RUN pip install --no-cache-dir -r requirements.txt

# Menyalin source code aplikasi
COPY . .

# Membuat pengguna non-root
RUN useradd --create-home appuser

USER appuser

# Mendefinisikan port aplikasi
EXPOSE 5000

# Menjalankan aplikasi Flask
CMD ["python", "-m", "flask", "--app", "app", "run", "--host=0.0.0.0", "--port=5000", "--no-debugger", "--no-reload"]