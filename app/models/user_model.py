"""
app/models/user_model.py — Model untuk tabel tb_user.
Berisi fungsi CRUD dan autentikasi pengguna.
"""
import bcrypt
from .db import get_connection


def find_by_email(email: str) -> dict | None:
    """Cari user berdasarkan email. Kembalikan dict atau None."""
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tb_user WHERE email = %s", (email,))
    user = cursor.fetchone()
    cursor.close()
    conn.close()
    return user


def email_exists(email: str) -> bool:
    """Periksa apakah email sudah terdaftar."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id_user FROM tb_user WHERE email = %s", (email,))
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result is not None


def create_user(nama: str, email: str, password_plain: str) -> None:
    """Buat akun user baru dengan password yang di-hash bcrypt."""
    pw_hash = bcrypt.hashpw(password_plain.encode(), bcrypt.gensalt()).decode()
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO tb_user (nama, email, password_hash, role) VALUES (%s, %s, %s, 'user')",
        (nama, email, pw_hash)
    )
    conn.commit()
    cursor.close()
    conn.close()


def verify_password(user: dict, password_plain: str) -> bool:
    """Verifikasi password plaintext terhadap hash bcrypt di database."""
    return bcrypt.checkpw(password_plain.encode(), user['password_hash'].encode())
