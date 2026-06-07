"""
app/__init__.py — App factory TOOTH.
Membuat instance Flask, mendaftarkan blueprint, dan template filters.
"""
import json
from datetime import datetime
from flask import Flask
from .config import Config


def create_app():
    app = Flask(__name__,
                template_folder='templates',   # app/templates/
                static_folder='static',        # app/static/
                static_url_path='/static')

    app.config.from_object(Config)

    # ── Daftarkan Blueprint (Controllers) ─────────────────────────
    from .controllers.auth_controller  import auth_bp
    from .controllers.user_controller  import user_bp
    from .controllers.admin_controller import admin_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(admin_bp)

    # ── Template Filters ──────────────────────────────────────────
    @app.template_filter('format_tanggal')
    def format_tanggal(dt):
        if dt is None:
            return '-'
        if isinstance(dt, str):
            try:
                dt = datetime.strptime(dt, '%Y-%m-%d %H:%M:%S')
            except Exception:
                return dt
        return dt.strftime('%d %b %Y, %H:%M')

    @app.template_filter('fromjson')
    def fromjson_filter(s):
        """Parse JSON string menjadi dict/list di template Jinja2."""
        try:
            return json.loads(s) if s else {}
        except Exception:
            return {}

    return app
