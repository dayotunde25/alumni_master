from flask import render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from app import db, login_manager
from . import users_bp
from .models import User
from .forms import RegistrationForm, LoginForm

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@users_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.home'))
    form = RegistrationForm()
    if form.validate_on_submit():
        existing_user = User.query.filter((User.username == form.username.data) | (User.email == form.email.data)).first()
        if existing_user:
            flash('Username or email already exists.', 'danger')
            return render_template('registration/register.html', form=form)
        user = User(
            username=form.username.data,
            email=form.email.data,
            first_name=form.first_name.data,
            last_name=form.last_name.data,
            phone=form.phone.data,
            role='student'
        )
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('Account created successfully! Please log in.', 'success')
        return redirect(url_for('users.login'))
    return render_template('registration/register.html', form=form)

@users_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.home'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember.data)
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('dashboard.home'))
        else:
            flash('Invalid username or password.', 'danger')
    return render_template('registration/login.html', form=form)

@users_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('users.login'))

@users_bp.route('/profile/<int:user_id>')
@login_required
def profile(user_id):
    user = User.query.get_or_404(user_id)
    return render_template('users/profile.html', profile_user=user)

@users_bp.route('/directory')
@login_required
def directory():
    users_query = User.query.filter(User.is_active == True, User.role != 'admin')

    role_filter = request.args.get('role')
    if role_filter:
        users_query = users_query.filter_by(role=role_filter)

    search_query = request.args.get('search')
    if search_query:
        search = f"%{search_query}%"
        users_query = users_query.filter(
            (User.first_name.ilike(search)) |
            (User.last_name.ilike(search)) |
            (User.username.ilike(search)) |
            (User.email.ilike(search))
        )

    page = request.args.get('page', 1, type=int)
    users_paginated = users_query.order_by(User.username).paginate(page=page, per_page=12)

    roles = User.ROLE_CHOICES if hasattr(User, 'ROLE_CHOICES') else []

    return render_template('users/directory.html', users=users_paginated, roles=roles, current_role=role_filter, search_query=search_query)
