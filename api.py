#!/usr/bin/env python3
# -*- encoding: utf-8 -*-

from datetime import datetime
from flask import Blueprint, request, jsonify
from models import License, db


api = Blueprint("api", __name__)


@api.route("/api/license", methods=["POST"])
def check_license():
    data = request.get_json()
    license_key = data.get("license_key")
    device_id = data.get("device_id")

    lic = License.query.filter_by(license_key=license_key).first()
    if not lic:
        return jsonify(success=False, message="授权码不存在")

    valid, msg = lic.is_valid(device_id)
    if not valid:
        return jsonify(success=False, message=msg)

    # 第一次绑定设备
    if not lic.device_id:
        lic.device_id = device_id
        db.session.commit()

    lic.last_check = datetime.now()
    db.session.commit()

    return jsonify(
        success=True,
        message="授权成功",
        expire_at=str(lic.expire_at)
    )
