from flask import Blueprint, jsonify, request

api_bp = Blueprint('api_bp', __name__)

# Dummy data for demo
USERS = [{"id": 1, "username": "admin"}]
DOMAINS = [{"id": 1, "name": "example.com"}, {"id": 2, "name": "mysite.org"}]
FILES = [{"id": "readme.txt", "name": "readme.txt", "size": 3.2}]

@api_bp.route('/api/users', methods=['GET'])
def get_users():
    return jsonify({"users": USERS})

@api_bp.route('/api/domains', methods=['GET'])
def get_domains():
    return jsonify({"domains": DOMAINS})

@api_bp.route('/api/files', methods=['GET'])
def get_files():
    return jsonify({"files": FILES})

# You can add more endpoints for POST, DELETE etc.
