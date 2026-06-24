# PBL0601 — Web Service Clone

Proyek ini adalah hasil *clone* dari `c004-webservice` untuk mendemonstrasikan integrasi RESTful Web Service dasar.

## Informasi Proyek
- **Framework:** **Python[1]** (Flask)
- **Library Tambahan:** Flask-RESTful, Peewee, Requests

## Cara Menjalankan

Proyek ini terbagi menjadi 2 bagian: Server (Penyedia API) dan Client (Pengkonsumsi API). Anda butuh 2 terminal.

### 1. Menjalankan Server
```bash
cd pbl0601-webservice/server
python -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt
python cars.py
```
*(Server akan berjalan di port 5000)*

### 2. Menjalankan Client
```bash
cd pbl0601-webservice/client
python -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt
python app.py
```
*(Client akan berjalan di port 5010)*

## Daftar Endpoint Server (API)
- `GET /api/cars` - Menampilkan semua mobil
- `GET /api/cars/<id>` - Menampilkan detail mobil
- `POST /api/cars` - Menambahkan mobil baru
- `PUT /api/cars/<id>` - Memperbarui data mobil
- `DELETE /api/cars/<id>` - Menghapus mobil
- `GET /api/cars/search?q=<keyword>` - Mencari mobil