#!/usr/bin/env python3
# -*- encoding: utf-8 -*-
from flask import session, redirect, url_for, request, render_template, flash, Blueprint
from models import User


auth = Blueprint("auth", __name__)


@auth.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            session["user_id"] = user.id
            flash("登录成功！", "success")
            next_page = request.args.get("next") or url_for("admin_index")
            return redirect(next_page)
        else:
            flash("用户名或密码错误", "danger")

    return render_template("login.html")


@auth.route("/logout")
def logout():
    session.clear()
    flash("已退出登录", "info")
    return redirect(url_for("login"))