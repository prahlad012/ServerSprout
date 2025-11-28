import os
from flask import Blueprint, render_template, request, send_from_directory, redirect, url_for, flash

file_bp = Blueprint('file_bp', __name__)

# Correct upload path for SERVERSPROUT/uploads
UPLOAD_FOLDER = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'uploads'))
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

def get_files():
    files = []
    print("UPLOAD_FOLDER:", UPLOAD_FOLDER)
    print("FILES IN FOLDER:", os.listdir(UPLOAD_FOLDER))
    for filename in os.listdir(UPLOAD_FOLDER):
        path = os.path.join(UPLOAD_FOLDER, filename)
        if os.path.isfile(path):
            files.append({
                "id": filename,
                "name": filename,
                "type": "File",
                "size": round(os.path.getsize(path) / 1024, 2)
            })
    print("FILES FOR TEMPLATE:", files)
    return files

@file_bp.route("/files", methods=["GET"])
def files():
    file_list = get_files()
    print("FILES SENT TO TEMPLATE:", file_list)
    return render_template("files.html", files=file_list)

@file_bp.route("/files/upload", methods=["POST"])
def upload_file():
    uploaded_file = request.files.get("file_upload")
    if uploaded_file:
        filepath = os.path.join(UPLOAD_FOLDER, uploaded_file.filename)
        uploaded_file.save(filepath)
        flash("File uploaded!", "success")
    else:
        flash("No file selected!", "danger")
    return redirect(url_for("file_bp.files"))

@file_bp.route("/files/download/<file_id>", methods=["GET"])
def download_file(file_id):
    return send_from_directory(UPLOAD_FOLDER, file_id, as_attachment=True)

@file_bp.route("/files/delete/<file_id>", methods=["POST"])
def delete_file(file_id):
    filepath = os.path.join(UPLOAD_FOLDER, file_id)
    if os.path.exists(filepath):
        os.remove(filepath)
        flash("File deleted!", "info")
    else:
        flash("File not found!", "warning")
    return redirect(url_for("file_bp.files"))
