#!/usr/bin/env python3
# -*- encoding: utf-8 -*-


from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash


db = SQLAlchemy()

class License(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    license_key = db.Column(db.String(64), unique=True, nullable=False)
    device_id = db.Column(db.String(128))
    expire_at = db.Column(db.DateTime)
    package = db.Column(db.String(20))   # trial / month / forever
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.now)
    last_check = db.Column(db.DateTime)
    
    def is_valid(self, device_id):
        if not self.is_active:
            return False, "授权已被封禁"
        if self.device_id and self.device_id != device_id:
            return False, "设备不匹配"
        if self.expire_at and datetime.now() > self.expire_at:
            return False, "授权已过期"
        return True, "授权有效"
    

class User(db.Model):
    __tablename__ = 'user'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)  # 是否是管理员
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    

    @staticmethod
    def init_user():
        if not User.query.filter_by(username='xxxxxxxxxxxxxxxxxxxx').first():
            user = User(
                username='xxxxxxxxxxxxxxxxxxxx',
                password_hash=generate_password_hash('123'),
                is_admin=True
            )
            db.session.add(user)
            db.session.commit()
