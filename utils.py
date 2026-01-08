#!/usr/bin/env python3
# -*- encoding: utf-8 -*-
from flask import session, redirect, url_for, request


def login_required(f):
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get("user_id"):
            return redirect(url_for("auth.login", next=request.url))
        return f(*args, **kwargs)
    return decorated_function