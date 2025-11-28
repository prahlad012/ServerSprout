import os
from flask import Flask, render_template
from views.dashboard_view import dashboard_bp
from src.routes.web_routes import web_bp
from src.controllers.file_controller import file_bp


# Define template folder location
TEMPLATE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ui', 'templates')
STATIC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'public')

app = Flask(__name__, template_folder=TEMPLATE_DIR, static_folder=STATIC_DIR, static_url_path='/public')
app.secret_key = "your_secret_key_here"


# Register Blueprints
app.register_blueprint(dashboard_bp)
app.register_blueprint(web_bp)
app.register_blueprint(file_bp)


# Home route: render dashboard.html template
@app.route("/")
def home():
    return render_template("dashboard.html")


if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)
