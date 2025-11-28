from flask import Blueprint, render_template, request, redirect, url_for, flash

domain_bp = Blueprint('domain_bp', __name__)

# Dummy domain data, actual me database ka use karen
DOMAINS = [
    {"id": 1, "name": "example.com", "status": "Active"},
    {"id": 2, "name": "mysite.org", "status": "Inactive"}
]

@domain_bp.route("/domain", methods=["GET"])
def domain_list():
    return render_template("domain.html", domains=DOMAINS)

@domain_bp.route("/domain/add", methods=["POST"])
def add_domain():
    name = request.form.get("domain_name")
    if name:
        new_id = len(DOMAINS) + 1
        DOMAINS.append({"id": new_id, "name": name, "status": "Active"})
        flash(f"Domain '{name}' added!", "success")
    return redirect(url_for("domain_bp.domain_list"))

@domain_bp.route("/domain/delete/<int:domain_id>", methods=["POST"])
def delete_domain(domain_id):
    global DOMAINS
    DOMAINS = [d for d in DOMAINS if d["id"] != domain_id]
    flash("Domain deleted!", "info")
    return redirect(url_for("domain_bp.domain_list"))

# DNS edit route placeholder
@domain_bp.route("/domain/dns/<int:domain_id>", methods=["GET", "POST"])
def edit_dns(domain_id):
    flash("DNS Edit not implemented yet.", "warning")
    return redirect(url_for("domain_bp.domain_list"))
