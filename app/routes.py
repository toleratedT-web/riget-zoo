
from flask import Blueprint, render_template, flash, redirect,  url_for, request
from app.forms import LoginForm, RegesterForm
from .models import User
from flask_login import login_user
main = Blueprint("main", __name__)

@main.route("/")
def home():
    return render_template('index.html', title = 'home')



@main.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()

    if form.validate_on_submit():
        # 1) Query user from DB
        user = User.query.filter_by(username=form.username.data).first()

        # 2) Validate user + password
        if user is None or not user.check_password(form.password.data):
            flash("Invalid username or password", "danger")
            return redirect(url_for("main.login"))

        # 3) Log user in
        login_user(user, remember=form.remember_me.data)

        # 4) Optional: redirect back where they came from
        next_page = request.args.get("next")
        return redirect(next_page or url_for("main.index"))

    return render_template('login.html', title='Sign In', form=form)
