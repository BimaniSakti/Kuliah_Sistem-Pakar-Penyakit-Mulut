"""
app/models/penyakit_model.py — Model untuk tabel tb_penyakit.
"""
from .db import get_connection


def get_all() -> list:
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tb_penyakit ORDER BY kode_penyakit")
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result


def get_by_kode(kode: str) -> dict | None:
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tb_penyakit WHERE kode_penyakit = %s", (kode,))
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result


def create(kode: str, nama: str, deskripsi: str, solusi: str) -> None:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO tb_penyakit (kode_penyakit, nama_penyakit, deskripsi, solusi) VALUES (%s,%s,%s,%s)",
        (kode, nama, deskripsi, solusi)
    )
    conn.commit()
    cursor.close()
    conn.close()


def update(kode: str, nama: str, deskripsi: str, solusi: str) -> None:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE tb_penyakit SET nama_penyakit=%s, deskripsi=%s, solusi=%s WHERE kode_penyakit=%s",
        (nama, deskripsi, solusi, kode)
    )
    conn.commit()
    cursor.close()
    conn.close()


def delete(kode: str) -> None:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tb_penyakit WHERE kode_penyakit=%s", (kode,))
    conn.commit()
    cursor.close()
    conn.close()
