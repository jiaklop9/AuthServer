#!/usr/bin/env python3
# -*- encoding: utf-8 -*-


from flask import Blueprint, request, redirect, url_for, render_template
from models import License, db
from datetime import datetime, timedelta
import secrets
from packages import PACKAGES
from utils import login_required


admin = Blueprint("admin", __name__)

@admin.route("/admin")
@login_required
def index():
    q = request.args.get("q", "")
    query = License.query
    if q:
        query = query.filter(
            (License.license_key.contains(q)) |
            (License.device_id.contains(q))
        )
    licenses = query.all()
    return render_template("admin.html", licenses=licenses)


@admin.route("/admin/create", methods=["POST"])
@login_required
def create_license():
    package_key = request.form.get("package")

    if package_key not in PACKAGES:
        return redirect("/admin")

    pkg = PACKAGES[package_key]

    expire_at = None
    if pkg["days"]:
        expire_at = datetime.now() + timedelta(days=pkg["days"])

    lic = License(
        license_key=secrets.token_hex(16),
        package=package_key,
        expire_at=expire_at
    )
    db.session.add(lic)
    db.session.commit()

    return redirect("/admin")

@admin.route("/admin/disable/<int:lic_id>")
@login_required
def disable(lic_id):
    lic = License.query.get(lic_id)
    lic.is_active = False
    db.session.commit()
    return redirect(url_for("admin.index"))


@admin.route("/admin/undisable/<int:lic_id>")
@login_required
def undisable(lic_id):
    lic = License.query.get(lic_id)
    lic.is_active = True
    db.session.commit()
    return redirect(url_for("admin.index"))


@admin.route("/admin/unbind/<int:lic_id>")
@login_required
def unbind(lic_id):
    lic = License.query.get(lic_id)
    lic.device_id = None
    db.session.commit()
    return redirect("/admin")