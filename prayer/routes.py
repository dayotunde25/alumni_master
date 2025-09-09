from flask import Blueprint, render_template, request
from .models import PrayerRequest

prayer_bp = Blueprint('prayer', __name__)

@prayer_bp.route('/prayer_wall')
def prayer_wall():
    prayer_requests_query = PrayerRequest.query.filter_by(is_approved=True)

    category_filter = request.args.get('category')
    if category_filter:
        prayer_requests_query = prayer_requests_query.filter_by(category=category_filter)

    page = request.args.get('page', 1, type=int)
    prayer_requests_paginated = prayer_requests_query.order_by(PrayerRequest.id.desc()).paginate(page=page, per_page=10)

    categories = PrayerRequest.CATEGORY_CHOICES if hasattr(PrayerRequest, 'CATEGORY_CHOICES') else []

    return render_template('prayer/prayer_wall.html',
                           prayer_requests=prayer_requests_paginated,
                           categories=categories,
                           current_category=category_filter)
