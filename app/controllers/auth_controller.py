"""
app/controllers/auth_controller.py — Blueprint untuk autentikasi.
Routes: GET /, GET/POST /login, GET/POST /register, GET /logout
"""
from flask import (Blueprint, render_template, request,
                   redirect, url_for, session, flash)

from ..models.user_model import find_by_email, email_exists, create_user, verify_password

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/')
def landing():
    """Landing page publik — dapat diakses siapapun tanpa login."""
    if 'user_id' in session:
        return redirect(url_for('admin.dashboard') if session.get('role') == 'admin'
                        else url_for('user.home'))
    return render_template('landing.html')


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Halaman login — route dipindah dari / ke /login."""
    if 'user_id' in session:
        return redirect(url_for('admin.dashboard') if session.get('role') == 'admin'
                        else url_for('user.home'))

    if request.method == 'POST':
        email    = request.form.get('email', '').strip()
        password = request.form.get('password', '').strip()

        if not email or not password:
            flash('Email dan password wajib diisi.', 'danger')
            return redirect(url_for('auth.login'))

        user = find_by_email(email)

        if user and verify_password(user, password):
            session['user_id'] = user['id_user']
            session['nama']    = user['nama']
            session['email']   = user['email']
            session['role']    = user['role']
            return redirect(url_for('admin.dashboard') if user['role'] == 'admin'
                            else url_for('user.home'))

        flash('Email atau password salah.', 'danger')

    return render_template('auth/login.html')


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        nama     = request.form.get('nama', '').strip()
        email    = request.form.get('email', '').strip()
        password = request.form.get('password', '').strip()
        konfirm  = request.form.get('konfirmasi', '').strip()

        if not all([nama, email, password, konfirm]):
            flash('Semua field wajib diisi.', 'danger')
            return redirect(url_for('auth.register'))
        if len(password) < 6:
            flash('Password minimal 6 karakter.', 'danger')
            return redirect(url_for('auth.register'))
        if password != konfirm:
            flash('Konfirmasi password tidak cocok.', 'danger')
            return redirect(url_for('auth.register'))
        if email_exists(email):
            flash('Email sudah terdaftar. Gunakan email lain.', 'danger')
            return redirect(url_for('auth.register'))

        create_user(nama, email, password)
        flash('Akun berhasil dibuat! Silakan login.', 'success')
        return redirect(url_for('auth.login'))

    return render_template('auth/register.html')


@auth_bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('auth.landing'))  # Kembali ke landing page
