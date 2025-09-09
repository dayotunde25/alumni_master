from flask import Blueprint, render_template, request
from .models import Announcement

events_bp = Blueprint('events', __name__)

@events_bp.route('/announcements')
def announcements():
    announcements_query = Announcement.query.filter_by(is_active=True)

    page = request.args.get('page', 1, type=int)
    announcements_paginated = announcements_query.order_by(Announcement.id.desc()).paginate(page=page, per_page=10)

    return render_template('events/announcements.html', announcements=announcements_paginated)
