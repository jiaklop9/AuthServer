#!/usr/bin/env python3
# -*- encoding: utf-8 -*-

from flask import Flask
from config import Config
from models import db
from api import api
from admin import admin
from auth import auth

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
app.register_blueprint(api)
app.register_blueprint(auth)
app.register_blueprint(admin)

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
