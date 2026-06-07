"""
app/controllers/admin_controller.py — Blueprint untuk halaman admin.
URL prefix: /admin
Semua route dilindungi dekorator admin_required.
"""
from functools import wraps

from flask import (Blueprint, render_template, request,
                   redirect, url_for, session, flash)

from ..models.penyakit_model import (get_all   as get_all_penyakit,
                                      create    as create_penyakit,
                                      update    as update_penyakit,
                                      delete    as delete_penyakit)
from ..models.gejala_model   import (get_all   as get_all_gejala,
                                      create    as create_gejala,
                                      update    as update_gejala,
                                      delete    as delete_gejala)
from ..models.aturan_model   import (get_all   as get_all_aturan,
                                      create    as create_aturan,
                                      update    as update_aturan,
                                      delete    as delete_aturan)
from ..models.riwayat_model  import get_all_admin, get_stats

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')


# ── Dekorator ─────────────────────────────────────────────────────────────────

def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session or session.get('role') != 'admin':
            flash('Akses ditolak. Halaman ini khusus admin.', 'danger')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated


# ── Dashboard ─────────────────────────────────────────────────────────────────

@admin_bp.route('/dashboard')
@admin_required
def dashboard():
    stats = get_stats()
    return render_template('admin/dashboard.html', **stats)


# ── Penyakit ──────────────────────────────────────────────────────────────────

@admin_bp.route('/penyakit')
@admin_required
def penyakit():
    return render_template('admin/penyakit.html', penyakit_list=get_all_penyakit())


@admin_bp.route('/penyakit/tambah', methods=['POST'])
@admin_required
def penyakit_tambah():
    kode = request.form.get('kode_penyakit', '').strip().upper()
    nama = request.form.get('nama_penyakit', '').strip()
    if not kode or not nama:
        flash('Kode dan nama penyakit wajib diisi.', 'danger')
    else:
        try:
            create_penyakit(kode, nama,
                            request.form.get('deskripsi', '').strip(),
                            request.form.get('solusi', '').strip())
            flash(f'Penyakit [{kode}] berhasil ditambahkan.', 'success')
        except Exception as e:
            flash(f'Gagal menambah penyakit: {e}', 'danger')
    return redirect(url_for('admin.penyakit'))


@admin_bp.route('/penyakit/edit', methods=['POST'])
@admin_required
def penyakit_edit():
    kode = request.form.get('kode_penyakit', '').strip()
    try:
        update_penyakit(kode,
                        request.form.get('nama_penyakit', '').strip(),
                        request.form.get('deskripsi', '').strip(),
                        request.form.get('solusi', '').strip())
        flash(f'Penyakit [{kode}] berhasil diperbarui.', 'success')
    except Exception as e:
        flash(f'Gagal memperbarui penyakit: {e}', 'danger')
    return redirect(url_for('admin.penyakit'))


@admin_bp.route('/penyakit/hapus/<kode>', methods=['POST'])
@admin_required
def penyakit_hapus(kode):
    try:
        delete_penyakit(kode)
        flash(f'Penyakit [{kode}] berhasil dihapus.', 'success')
    except Exception as e:
        flash(f'Gagal menghapus penyakit: {e}', 'danger')
    return redirect(url_for('admin.penyakit'))


# ── Gejala ────────────────────────────────────────────────────────────────────

@admin_bp.route('/gejala')
@admin_required
def gejala():
    return render_template('admin/gejala.html', gejala_list=get_all_gejala())


@admin_bp.route('/gejala/tambah', methods=['POST'])
@admin_required
def gejala_tambah():
    kode = request.form.get('kode_gejala', '').strip().upper()
    nama = request.form.get('nama_gejala', '').strip()
    if not kode or not nama:
        flash('Kode dan nama gejala wajib diisi.', 'danger')
    else:
        try:
            create_gejala(kode, nama, request.form.get('keterangan', '').strip())
            flash(f'Gejala [{kode}] berhasil ditambahkan.', 'success')
        except Exception as e:
            flash(f'Gagal menambah gejala: {e}', 'danger')
    return redirect(url_for('admin.gejala'))


@admin_bp.route('/gejala/edit', methods=['POST'])
@admin_required
def gejala_edit():
    kode = request.form.get('kode_gejala', '').strip()
    try:
        update_gejala(kode,
                      request.form.get('nama_gejala', '').strip(),
                      request.form.get('keterangan', '').strip())
        flash(f'Gejala [{kode}] berhasil diperbarui.', 'success')
    except Exception as e:
        flash(f'Gagal memperbarui gejala: {e}', 'danger')
    return redirect(url_for('admin.gejala'))


@admin_bp.route('/gejala/hapus/<kode>', methods=['POST'])
@admin_required
def gejala_hapus(kode):
    try:
        delete_gejala(kode)
        flash(f'Gejala [{kode}] berhasil dihapus.', 'success')
    except Exception as e:
        flash(f'Gagal menghapus gejala: {e}', 'danger')
    return redirect(url_for('admin.gejala'))


# ── Basis Aturan ──────────────────────────────────────────────────────────────

@admin_bp.route('/basis')
@admin_required
def basis():
    filter_kode = request.args.get('filter_penyakit', '')
    return render_template('admin/basis.html',
                           aturan_list=get_all_aturan(filter_kode or None),
                           penyakit_list=get_all_penyakit(),
                           gejala_list=get_all_gejala(),
                           filter_kode=filter_kode)


@admin_bp.route('/basis/tambah', methods=['POST'])
@admin_required
def basis_tambah():
    kode_gejala   = request.form.get('kode_gejala', '').strip()
    kode_penyakit = request.form.get('kode_penyakit', '').strip()
    nilai_cf      = request.form.get('nilai_cf_pakar', '').strip()
    try:
        cf = float(nilai_cf)
        if not (0.0 <= cf <= 1.0):
            raise ValueError("CF harus antara 0 dan 1")
        create_aturan(kode_gejala, kode_penyakit, cf)
        flash(f'Aturan IF {kode_gejala} THEN {kode_penyakit} [CF={cf}] berhasil ditambahkan.', 'success')
    except Exception as e:
        flash(f'Gagal menambah aturan: {e}', 'danger')
    return redirect(url_for('admin.basis'))


@admin_bp.route('/basis/edit', methods=['POST'])
@admin_required
def basis_edit():
    try:
        cf = float(request.form.get('nilai_cf_pakar', 0))
        if not (0.0 <= cf <= 1.0):
            raise ValueError("CF harus antara 0 dan 1")
        update_aturan(request.form.get('id_aturan'), cf)
        flash(f'Nilai CF berhasil diperbarui menjadi {cf}.', 'success')
    except Exception as e:
        flash(f'Gagal memperbarui aturan: {e}', 'danger')
    return redirect(url_for('admin.basis'))


@admin_bp.route('/basis/hapus/<int:id_aturan>', methods=['POST'])
@admin_required
def basis_hapus(id_aturan):
    try:
        delete_aturan(id_aturan)
        flash('Aturan berhasil dihapus.', 'success')
    except Exception as e:
        flash(f'Gagal menghapus aturan: {e}', 'danger')
    return redirect(url_for('admin.basis'))


# ── Riwayat ───────────────────────────────────────────────────────────────────

@admin_bp.route('/riwayat')
@admin_required
def riwayat():
    filter_penyakit = request.args.get('filter_penyakit', '')
    filter_tanggal  = request.args.get('filter_tanggal', '')
    penyakit_list   = [p['nama_penyakit'] for p in get_all_penyakit()]
    return render_template('admin/riwayat.html',
                           riwayat_list=get_all_admin(filter_penyakit or None,
                                                      filter_tanggal  or None),
                           penyakit_list=penyakit_list,
                           filter_penyakit=filter_penyakit,
                           filter_tanggal=filter_tanggal)
