"""
app/models/gejala_model.py — Model untuk tabel tb_gejala.
"""
from .db import get_connection


def get_all() -> list:
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tb_gejala ORDER BY kode_gejala")
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result


def get_all_kode() -> list:
    """Kembalikan hanya list kode gejala."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT kode_gejala FROM tb_gejala ORDER BY kode_gejala")
    result = [r[0] for r in cursor.fetchall()]
    cursor.close()
    conn.close()
    return result


def get_names_by_kode(kode_list: list) -> dict:
    """Kembalikan {kode: nama} untuk daftar kode tertentu."""
    if not kode_list:
        return {}
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    fmt = ','.join(['%s'] * len(kode_list))
    cursor.execute(
        f"SELECT kode_gejala, nama_gejala FROM tb_gejala WHERE kode_gejala IN ({fmt})",
        kode_list
    )
    result = {g['kode_gejala']: g['nama_gejala'] for g in cursor.fetchall()}
    cursor.close()
    conn.close()
    return result


def get_grouped_by_penyakit() -> list:
    """
    Kembalikan gejala yang dikelompokkan per penyakit (untuk form konsultasi).
    Setiap elemen berisi: kode_penyakit, nama_penyakit, gejala (list).
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT kode_penyakit, nama_penyakit FROM tb_penyakit ORDER BY kode_penyakit")
    penyakit_map = {p['kode_penyakit']: p['nama_penyakit'] for p in cursor.fetchall()}

    cursor.execute("""
        SELECT g.kode_gejala, g.nama_gejala, g.keterangan, a.kode_penyakit
        FROM tb_gejala g
        JOIN tb_aturan a ON g.kode_gejala = a.kode_gejala
        ORDER BY a.kode_penyakit, g.kode_gejala
    """)
    rows = cursor.fetchall()
    cursor.close()
    conn.close()

    groups: dict = {}
    for row in rows:
        kp = row['kode_penyakit']
        if kp not in groups:
            groups[kp] = {
                'kode_penyakit': kp,
                'nama_penyakit': penyakit_map.get(kp, kp),
                'gejala': []
            }
        groups[kp]['gejala'].append({
            'kode_gejala': row['kode_gejala'],
            'nama_gejala': row['nama_gejala'],
            'keterangan' : row['keterangan'] or ''
        })

    return list(groups.values())


def create(kode: str, nama: str, keterangan: str) -> None:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO tb_gejala (kode_gejala, nama_gejala, keterangan) VALUES (%s,%s,%s)",
        (kode, nama, keterangan)
    )
    conn.commit()
    cursor.close()
    conn.close()


def update(kode: str, nama: str, keterangan: str) -> None:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE tb_gejala SET nama_gejala=%s, keterangan=%s WHERE kode_gejala=%s",
        (nama, keterangan, kode)
    )
    conn.commit()
    cursor.close()
    conn.close()


def delete(kode: str) -> None:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tb_gejala WHERE kode_gejala=%s", (kode,))
    conn.commit()
    cursor.close()
    conn.close()
