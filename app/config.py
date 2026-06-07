"""
app/config.py — Konfigurasi aplikasi TOOTH.

Nilai dibaca dari environment variable (.env) jika tersedia,
jika tidak akan menggunakan nilai default di sini.
Salin .env.example menjadi .env untuk kustomisasi lokal.
"""
import os


class Config:
    # Flask
    SECRET_KEY = os.getenv('SECRET_KEY', 'rahasia')

    # MySQL
    MYSQL_HOST     = os.getenv('MYSQL_HOST',     'localhost')
    MYSQL_USER     = os.getenv('MYSQL_USER',     'root')
    MYSQL_PASSWORD = os.getenv('MYSQL_PASSWORD', '')
    MYSQL_DATABASE = os.getenv('MYSQL_DATABASE', 'db_penyakit_gigi')
