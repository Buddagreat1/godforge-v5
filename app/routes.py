from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required, current_user
from .models import User
from .extensions import db

main = Blueprint("main", __name__)


@main.route("/")
@login_required
def home():
    print("Logged in:", current_user.is_authenticated)
    print("Username:", current_user.username)
    return render_template("index.html")


@main.route("/members")
@login_required
def members():
    users = User.query.all()
    return render_template("members.html", users=users)


@main.route("/news")
def news():

    posts = [
        {
            "title": "GodForge V5 Launch",
            "date": "March 2026",
            "author": "Admin",
            "content": "Welcome to the new GodForge platform. Profiles, members, and forge systems are now live."
        },
        {
            "title": "Avatar System Added",
            "date": "March 2026",
            "author": "Admin",
            "content": "Players can now choose from multiple avatars and customize their profiles."
        }
    ]

    return render_template("news.html", posts=posts)


@main.route("/forge")
def forge():
    return render_template("forge.html")


@main.route("/settings")
def settings():
    return render_template("settings.html")


@main.route("/profile")
@login_required
def profile():
    return render_template("profile.html", user=current_user)


@main.route("/user/<username>")
@login_required
def view_user(username):
    user = User.query.filter_by(username=username).first_or_404()
    return render_template("profile.html", user=user)


@main.route("/edit-profile", methods=["GET", "POST"])
@login_required
def edit_profile():

    if request.method == "POST":
        current_user.bio = request.form.get("bio")
        current_user.avatar = request.form.get("avatar")

        db.session.commit()

        return redirect(url_for("main.profile"))

    return render_template("edit_profile.html")

from flask_login import login_required, current_user, logout_user
from .extensions import db

@main.route("/delete_profile", methods=["POST"])
@login_required
def delete_profile():

    user = current_user

    logout_user()

    db.session.delete(user)
    db.session.commit()

    return redirect(url_for("auth.login"))