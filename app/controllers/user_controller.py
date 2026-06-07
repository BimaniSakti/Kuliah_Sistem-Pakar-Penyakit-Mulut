"""
app/controllers/user_controller.py — Blueprint untuk halaman pengguna.
"""
import json
from functools import wraps

from flask import (Blueprint, render_template, request,
                   redirect, url_for, session, flash)

from ..models.penyakit_model import get_all as get_all_penyakit
from ..models.gejala_model   import (get_all_kode, get_all as get_all_gejala,
                                      get_names_by_kode)
from ..models.aturan_model   import get_all_rules
from ..models.riwayat_model  import (create as create_riwayat,
                                      get_by_id as get_riwayat_by_id,
                                      get_by_user)
from ..utils.cf_engine       import hitung_cf

user_bp = Blueprint('user', __name__)


def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            flash('Silakan login terlebih dahulu.', 'warning')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated


@user_bp.route('/user')
@login_required
def home():
    return render_template('user/home.html', penyakit_list=get_all_penyakit())


@user_bp.route('/konsultasi')
@login_required
def konsultasi():
    # Flat list — semua gejala tanpa pengelompokan per penyakit
    gejala_list = get_all_gejala()
    return render_template('user/konsultasi.html', gejala_list=gejala_list)


@user_bp.route('/diagnosa', methods=['POST'])
@login_required
def diagnosa():
    semua_kode  = get_all_kode()
    gejala_user = {}
    for kode in semua_kode:
        nilai = float(request.form.get(kode, 0) or 0)
        if nilai > 0:
            gejala_user[kode] = nilai

    if not gejala_user:
        flash('Pilih minimal 1 gejala sebelum melakukan diagnosa.', 'warning')
        return redirect(url_for('user.konsultasi'))

    penyakit_list = get_all_penyakit()
    rules         = get_all_rules()
    gejala_all    = get_all_gejala()
    gejala_info   = {g['kode_gejala']: g['nama_gejala'] for g in gejala_all}

    hasil_list = hitung_cf(gejala_user, penyakit_list, rules, gejala_info)

    diagnosis_utama = hasil_list[0]['nama_penyakit'] if hasil_list else 'Tidak terdeteksi'
    hasil_cf_json   = {h['kode_penyakit']: h['cf_final'] for h in hasil_list}

    id_riwayat = create_riwayat(
        session['user_id'],
        gejala_user,
        hasil_cf_json,
        diagnosis_utama
    )

    return redirect(url_for('user.hasil', id_riwayat=id_riwayat))


@user_bp.route('/hasil/<int:id_riwayat>')
@login_required
def hasil(id_riwayat):
    riwayat = get_riwayat_by_id(id_riwayat, session['user_id'])
    if not riwayat:
        flash('Data hasil diagnosa tidak ditemukan.', 'danger')
        return redirect(url_for('user.home'))

    gejala_user = json.loads(riwayat['gejala_input'])

    penyakit_list = get_all_penyakit()
    rules         = get_all_rules()
    gejala_all    = get_all_gejala()
    gejala_info   = {g['kode_gejala']: g['nama_gejala'] for g in gejala_all}

    hasil_list = hitung_cf(gejala_user, penyakit_list, rules, gejala_info)

    nama_gejala    = get_names_by_kode(list(gejala_user.keys()))
    gejala_dipilih = [
        {'kode': k, 'nama': nama_gejala.get(k, k), 'cf_user': v}
        for k, v in sorted(gejala_user.items())
    ]

    return render_template('user/hasil.html',
                           riwayat=riwayat,
                           gejala_dipilih=gejala_dipilih,
                           hasil_list=hasil_list,
                           ada_hasil=len(hasil_list) > 0)


@user_bp.route('/riwayat')
@login_required
def riwayat():
    riwayat_list = get_by_user(session['user_id'])
    return render_template('user/riwayat.html', riwayat_list=riwayat_list)
