from flask import Blueprint, render_template, request, url_for, redirect, flash
from pokemon.extensions import db, bcrypt
from pokemon.models import User
from flask_login import login_user, logout_user, login_required

user_bp = Blueprint('users', __name__, template_folder='templates')

@user_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')

        if not username or not password or not confirm_password:
            flash('Please fill in all fields.', 'danger')
            return redirect(url_for('users.register'))

        if password != confirm_password:
            flash('Passwords do not match!', 'danger')
            return redirect(url_for('users.register'))

        query = db.select(User).where(User.username == username)
        existing_user = db.session.scalar(query)

        if existing_user:
            flash('Username already exists!', 'warning')
            return redirect(url_for('users.register'))

        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')

        new_user = User(username=username, password=hashed_password)
        db.session.add(new_user)
        db.session.commit()

        flash('Register successful! Please login.', 'success')
        return redirect(url_for('users.login'))

    return render_template('users/register.html', title='Register Page')

@user_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        query = db.select(User).where(User.username == username)
        user = db.session.scalar(query)

        if user and bcrypt.check_password_hash(user.password, password):
            login_user(user)
            flash('Login successful!', 'success')
            return redirect(url_for('users.login'))

        else:
            flash('Invalid username or password.', 'danger')
            return redirect(url_for('users.login'))

    return render_template('users/login.html', title='Login Page')

@user_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Logged out successfully.', 'info')
    return redirect(url_for('users.login'))               
