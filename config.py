#!/usr/bin/env python3
# -*- encoding: utf-8 -*-

class Config:
    SECRET_KEY = "veryveryveryveryhardtoguess"
    SQLALCHEMY_DATABASE_URI = "sqlite:///license.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
