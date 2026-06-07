"""
app/models/riwayat_model.py — Model untuk tabel tb_riwayat (riwayat konsultasi).
"""
import json
from .db import get_connection


def create(id_user: int, gejala_input: dict, hasil_cf: dict, diagnosis: str) -> int:
    """Simpan hasil konsultasi, kembalikan id_riwayat yang baru."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO tb_riwayat (id_user, gejala_input, hasil_cf, diagnosis)
        VALUES (%s, %s, %s, %s)
    """, (id_user, json.dumps(gejala_input), json.dumps(hasil_cf), diagnosis))
    conn.commit()
    id_riwayat = cursor.lastrowid
    cursor.close()
    conn.close()
    return id_riwayat


def get_by_id(id_riwayat: int, id_user: int) -> dict | None:
    """Ambil satu riwayat milik user tertentu (keamanan: id_user harus cocok)."""
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT r.*, u.nama AS nama_user
        FROM tb_riwayat r
        JOIN tb_user u ON r.id_user = u.id_user
        WHERE r.id_riwayat = %s AND r.id_user = %s
    """, (id_riwayat, id_user))
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result


def get_by_user(id_user: int) -> list:
    """Ambil semua riwayat milik satu user, diurutkan terbaru dulu."""
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        "SELECT * FROM tb_riwayat WHERE id_user = %s ORDER BY tanggal DESC",
        (id_user,)
    )
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result


def get_all_admin(filter_penyakit: str = None, filter_tanggal: str = None) -> list:
    """Ambil semua riwayat untuk admin dengan filter opsional."""
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query  = """
        SELECT r.id_riwayat, r.tanggal, r.diagnosis, r.gejala_input, r.hasil_cf,
               u.nama AS nama_user, u.email
        FROM tb_riwayat r
        LEFT JOIN tb_user u ON r.id_user = u.id_user
        WHERE 1=1
    """
    params = []
    if filter_penyakit:
        query += " AND r.diagnosis LIKE %s"
        params.append(f'%{filter_penyakit}%')
    if filter_tanggal:
        query += " AND DATE(r.tanggal) = %s"
        params.append(filter_tanggal)
    query += " ORDER BY r.tanggal DESC"

    cursor.execute(query, params)
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result


def get_stats() -> dict:
    """Kumpulkan semua statistik untuk dashboard admin dalam satu fungsi."""
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    stats = {}

    cursor.execute("SELECT COUNT(*) AS total FROM tb_penyakit")
    stats['total_penyakit'] = cursor.fetchone()['total']

    cursor.execute("SELECT COUNT(*) AS total FROM tb_gejala")
    stats['total_gejala'] = cursor.fetchone()['total']

    cursor.execute("SELECT COUNT(*) AS total FROM tb_aturan")
    stats['total_aturan'] = cursor.fetchone()['total']

    cursor.execute("SELECT COUNT(*) AS total FROM tb_riwayat")
    stats['total_konsultasi'] = cursor.fetchone()['total']

    cursor.execute("SELECT COUNT(*) AS total FROM tb_user WHERE role='user'")
    stats['total_user'] = cursor.fetchone()['total']

    cursor.execute("""
        SELECT diagnosis, COUNT(*) AS jumlah FROM tb_riwayat
        WHERE diagnosis != 'Tidak terdeteksi'
        GROUP BY diagnosis ORDER BY jumlah DESC LIMIT 1
    """)
    stats['top_penyakit'] = cursor.fetchone()

    cursor.execute("""
        SELECT diagnosis, COUNT(*) AS jumlah FROM tb_riwayat
        WHERE diagnosis != 'Tidak terdeteksi'
        GROUP BY diagnosis ORDER BY jumlah DESC
    """)
    stats['chart_data'] = cursor.fetchall()

    cursor.close()
    conn.close()
    return stats
