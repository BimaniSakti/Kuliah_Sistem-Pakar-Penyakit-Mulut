"""
app/models/aturan_model.py — Model untuk tabel tb_aturan (basis pengetahuan CF).
"""
from .db import get_connection


def get_all(filter_penyakit: str = None) -> list:
    """Ambil semua aturan dengan JOIN ke gejala dan penyakit. Opsional filter per penyakit."""
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    base_query = """
        SELECT a.id_aturan, a.kode_gejala, a.kode_penyakit, a.nilai_cf_pakar,
               g.nama_gejala, p.nama_penyakit
        FROM tb_aturan a
        JOIN tb_gejala g   ON a.kode_gejala   = g.kode_gejala
        JOIN tb_penyakit p ON a.kode_penyakit = p.kode_penyakit
    """
    if filter_penyakit:
        cursor.execute(base_query + " WHERE a.kode_penyakit = %s ORDER BY a.kode_penyakit, a.kode_gejala",
                       (filter_penyakit,))
    else:
        cursor.execute(base_query + " ORDER BY a.kode_penyakit, a.kode_gejala")

    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result


def get_all_rules() -> list:
    """Ambil semua aturan mentah (tanpa JOIN) — digunakan oleh mesin CF."""
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT kode_gejala, kode_penyakit, nilai_cf_pakar FROM tb_aturan")
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result


def create(kode_gejala: str, kode_penyakit: str, nilai_cf: float) -> None:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO tb_aturan (kode_gejala, kode_penyakit, nilai_cf_pakar) VALUES (%s,%s,%s)",
        (kode_gejala, kode_penyakit, nilai_cf)
    )
    conn.commit()
    cursor.close()
    conn.close()


def update(id_aturan: int, nilai_cf: float) -> None:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE tb_aturan SET nilai_cf_pakar=%s WHERE id_aturan=%s",
        (nilai_cf, id_aturan)
    )
    conn.commit()
    cursor.close()
    conn.close()


def delete(id_aturan: int) -> None:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tb_aturan WHERE id_aturan=%s", (id_aturan,))
    conn.commit()
    cursor.close()
    conn.close()
