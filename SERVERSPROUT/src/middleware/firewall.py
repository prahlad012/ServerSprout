from flask import request, abort

ALLOWED_IPS = ["127.0.0.1"]  # Development ke liye, production me safe IPs add karein

def ip_check():
    client_ip = request.remote_addr
    if client_ip not in ALLOWED_IPS:
        abort(403)  # Forbidden

# Use this in any route:
# @app.before_request
# def restrict_ip():
#     ip_check()
