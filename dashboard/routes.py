from flask import render_template
from flask_login import login_required, current_user
from datetime import date
from app import db
from . import dashboard_bp
from users.models import User
from events.models import Announcement
from gallery.models import MediaItem

@dashboard_bp.route('/')
@login_required
def home():
    today = date.today()
    birthday_users = User.query.filter_by(birthday_month=today.month, birthday_day=today.day).all()
    recent_announcements = Announcement.query.filter_by(is_active=True).order_by(Announcement.created_at.desc()).limit(5).all()
    recent_media = MediaItem.query.filter_by(is_approved=True).order_by(MediaItem.uploaded_at.desc()).limit(6).all()

    return render_template('dashboard/home.html', birthday_users=birthday_users,
                           recent_announcements=recent_announcements, recent_media=recent_media)
