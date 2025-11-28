from flask import Blueprint, render_template

dashboard_bp = Blueprint('dashboard_bp', __name__)

@dashboard_bp.route('/dashboard')
def dashboard():
    # Sample data; in actual use, fetch from database or API
    stats = {
        'websites': 3,
        'domains': 2,
        'emails': 4,
        'ai_status': 'Healthy'
    }
    return render_template('dashboard.html', stats=stats)
