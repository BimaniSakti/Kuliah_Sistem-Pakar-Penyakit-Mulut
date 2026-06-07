"""
app/utils/cf_engine.py — Mesin Perhitungan Certainty Factor (fungsi murni).

Fungsi ini TIDAK mengakses database sendiri.
Controller menyuplai data, CF engine hanya menghitung.

Formula PRD §5:
  CF(H,E)_i   = CF_pakar_i × CF_user_i
  CF_combine  = CF_lama + CF_baru × (1 − CF_lama)   [iteratif]
  CF_final(D) = hasil kombinasi akhir seluruh gejala relevan
"""


def get_label_cf(cf_final: float) -> str:
    """Label interpretatif berdasarkan nilai CF final."""
    if cf_final >= 0.80:
        return "Sangat Mungkin"
    elif cf_final >= 0.60:
        return "Kemungkinan Besar"
    elif cf_final >= 0.40:
        return "Mungkin"
    else:
        return "Perlu Perhatian"


def get_label_color(cf_final: float) -> str:
    """Warna badge sesuai tingkat keyakinan."""
    if cf_final >= 0.80:
        return "#27ae60"
    elif cf_final >= 0.60:
        return "#2980b9"
    elif cf_final >= 0.40:
        return "#f39c12"
    else:
        return "#e74c3c"


def hitung_cf(gejala_user: dict,
              penyakit_list: list,
              rules: list,
              gejala_info: dict) -> list:
    """
    Hitung CF untuk semua penyakit berdasarkan gejala yang dipilih user.

    Args:
        gejala_user   (dict): {kode_gejala: cf_user_value}  — hanya yang > 0
        penyakit_list (list): hasil get_all() dari penyakit_model
        rules         (list): hasil get_all_rules() dari aturan_model
        gejala_info   (dict): {kode_gejala: nama_gejala}

    Returns:
        list: Daftar dict hasil diagnosa, CF ≥ 0.2, diurutkan CF tertinggi.
    """
    hasil_list = []

    for penyakit in penyakit_list:
        kode_penyakit = penyakit['kode_penyakit']

        # ── Step 1: Hitung CF per gejala ──────────────────────────
        steps_gejala: list = []
        cf_values:    list = []

        for rule in rules:
            if rule['kode_penyakit'] != kode_penyakit:
                continue
            kode_gejala = rule['kode_gejala']
            if kode_gejala not in gejala_user or gejala_user[kode_gejala] <= 0:
                continue

            cf_pakar = float(rule['nilai_cf_pakar'])
            cf_user  = float(gejala_user[kode_gejala])
            cf_hasil = round(cf_pakar * cf_user, 4)

            steps_gejala.append({
                'kode_gejala': kode_gejala,
                'nama_gejala': gejala_info.get(kode_gejala, kode_gejala),
                'cf_pakar'   : cf_pakar,
                'cf_user'    : cf_user,
                'cf_hasil'   : cf_hasil,
                'formula'    : f"{cf_pakar} × {cf_user} = {cf_hasil}"
            })
            cf_values.append(cf_hasil)

        # ── Step 2: Kombinasi CF secara iteratif ──────────────────
        steps_kombinasi: list = []

        if not cf_values:
            cf_final = 0.0
        elif len(cf_values) == 1:
            cf_final = cf_values[0]
        else:
            cf_combine = cf_values[0]
            for i in range(1, len(cf_values)):
                cf_lama    = round(cf_combine, 4)
                cf_baru    = round(cf_values[i], 4)
                hasil_kali = round(cf_baru * (1 - cf_lama), 4)
                cf_combine  = round(cf_lama + hasil_kali, 4)
                steps_kombinasi.append({
                    'iterasi'   : i,
                    'cf_lama'   : cf_lama,
                    'cf_baru'   : cf_baru,
                    'hasil_kali': hasil_kali,
                    'cf_combine': cf_combine,
                })
            cf_final = cf_combine

        # Hanya sertakan jika CF ≥ threshold 0.2
        if cf_final < 0.2:
            continue

        hasil_list.append({
            'kode_penyakit'  : kode_penyakit,
            'nama_penyakit'  : penyakit['nama_penyakit'],
            'deskripsi'      : penyakit.get('deskripsi', ''),
            'solusi'         : penyakit.get('solusi', ''),
            'cf_final'       : cf_final,
            'persentase'     : round(cf_final * 100, 2),
            'label'          : get_label_cf(cf_final),
            'warna'          : get_label_color(cf_final),
            'steps_gejala'   : steps_gejala,
            'steps_kombinasi': steps_kombinasi,
        })

    hasil_list.sort(key=lambda x: x['cf_final'], reverse=True)
    return hasil_list
