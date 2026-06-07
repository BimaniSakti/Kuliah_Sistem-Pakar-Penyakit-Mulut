"""
run.py — Entry point aplikasi TOOTH.
Jalankan dengan: python run.py
Atau gunakan   : start.bat (Windows)
"""
import os
from dotenv import load_dotenv

# Muat variabel dari .env jika file tersedia
load_dotenv()

from app import create_app

flask_app = create_app()

if __name__ == '__main__':
    host  = os.getenv('HOST', '0.0.0.0')
    port  = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', '1') == '1'

    flask_app.run(debug=debug, host=host, port=port)
