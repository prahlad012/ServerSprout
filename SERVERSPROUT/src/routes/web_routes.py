from flask import Blueprint, render_template, send_from_directory
import os

web_bp = Blueprint('web_bp', __name__)


@web_bp.route('/login')
def login_page():
    return render_template('login.html')


@web_bp.route('/dashboard')
def dashboard_page():
    return render_template('dashboard.html')


@web_bp.route('/domain')
def domain_page():
    return render_template('domain.html')


@web_bp.route('/ai')
def ai_page():
    return render_template('ai.html')


# AutoGSTR React App Route
@web_bp.route('/autogstr')
@web_bp.route('/autogstr/<path:path>')
def serve_autogstr(path='index.html'):
    autogstr_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'public', 'autogstr')
    return send_from_directory(autogstr_dir, path)
