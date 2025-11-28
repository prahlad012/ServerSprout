import os

# General settings
DEBUG = True
SECRET_KEY = os.getenv('SECRET_KEY', 'your_secret_key_here')

# Database config (example, agar DB use ho)
DB_NAME = os.getenv('DB_NAME', 'serversprout_db')
DB_USER = os.getenv('DB_USER', 'root')
DB_PASSWORD = os.getenv('DB_PASSWORD', '')
DB_HOST = os.getenv('DB_HOST', 'localhost')

# Other feature flags
ENABLE_AI = True
UPLOAD_FOLDER = os.getenv('UPLOAD_FOLDER', 'SERVERSPROUT/uploads')
