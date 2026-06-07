"""
seed_admin.py — Jalankan SEKALI untuk membuat akun admin default.

Usage:
    python seed_admin.py

Akun yang dibuat:
    Email    : admin@tooth.com
    Password : admin123
    Role     : admin
"""
from app import create_app


def seed_admin():
    flask_app = create_app()
    with flask_app.app_context():
        import bcrypt
        from app.models.db         import get_connection
        from app.models.user_model import email_exists

        if email_exists('admin@tooth.com'):
            print("[INFO] Admin sudah ada. Tidak perlu seed ulang.")
            return

        pw_hash = bcrypt.hashpw(b'admin123', bcrypt.gensalt()).decode()
        conn    = get_connection()
        cursor  = conn.cursor()
        cursor.execute("""
            INSERT INTO tb_user (nama, email, password_hash, role)
            VALUES (%s, %s, %s, %s)
        """, ('Administrator', 'admin@tooth.com', pw_hash, 'admin'))
        conn.commit()
        cursor.close()
        conn.close()

        print("[SUCCESS] Akun admin berhasil dibuat.")
        print("  Email    : admin@tooth.com")
        print("  Password : admin123")


if __name__ == '__main__':
    seed_admin()
