from flask import Blueprint, render_template, request
from .models import MentorProfile

mentorship_bp = Blueprint('mentorship', __name__)

@mentorship_bp.route('/mentors')
def mentors():
    mentors_query = MentorProfile.query.filter_by(is_active=True)

    expertise_filter = request.args.get('expertise')
    if expertise_filter:
        mentors_query = mentors_query.filter(MentorProfile.expertise_areas.ilike(f"%{expertise_filter}%"))

    page = request.args.get('page', 1, type=int)
    mentors_paginated = mentors_query.order_by(MentorProfile.id.desc()).paginate(page=page, per_page=12)

    expertise_areas = MentorProfile.EXPERTISE_AREAS if hasattr(MentorProfile, 'EXPERTISE_AREAS') else []

    return render_template('mentorship/mentors.html',
                           mentors=mentors_paginated,
                           expertise_areas=expertise_areas,
                           current_expertise=expertise_filter)
