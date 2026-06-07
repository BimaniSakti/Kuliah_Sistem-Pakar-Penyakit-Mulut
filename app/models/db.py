"""
app/models/db.py — Helper koneksi database MySQL.
Mengambil konfigurasi dari Flask current_app.
"""
import mysql.connector
from mysql.connector import Error
from flask import current_app


def get_connection():
    """Buat dan kembalikan koneksi MySQL menggunakan konfigurasi Flask."""
    try:
        return mysql.connector.connect(
            host=current_app.config['MYSQL_HOST'],
            user=current_app.config['MYSQL_USER'],
            password=current_app.config['MYSQL_PASSWORD'],
            database=current_app.config['MYSQL_DATABASE']
        )
    except Error as e:
        print(f"[DB ERROR] Gagal koneksi: {e}")
        return None
