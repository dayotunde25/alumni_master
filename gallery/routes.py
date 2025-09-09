from flask import Blueprint, render_template, request
from flask_login import login_required
from app import db
from .models import MediaItem

gallery_bp = Blueprint('gallery', __name__)

@gallery_bp.route('/')
def index():
    media_items_query = MediaItem.query.filter_by(is_approved=True)

    event_filter = request.args.get('event')
    media_type_filter = request.args.get('media_type')
    session_filter = request.args.get('session')

    if event_filter:
        media_items_query = media_items_query.filter_by(event_id=event_filter)

    if media_type_filter:
        media_items_query = media_items_query.filter_by(media_type=media_type_filter)

    if session_filter:
        media_items_query = media_items_query.filter_by(session=session_filter)

    page = request.args.get('page', 1, type=int)
    media_items_paginated = media_items_query.order_by(MediaItem.id.desc()).paginate(page=page, per_page=12)

    # Removed Event import and usage due to import error
    events = []
    media_types = MediaItem.MEDIA_TYPES if hasattr(MediaItem, 'MEDIA_TYPES') else []
    sessions = db.session.query(MediaItem.session).distinct().all()
    sessions = [s[0] for s in sessions]

    return render_template('gallery/index.html',
                           media_items=media_items_paginated,
                           events=events,
                           media_types=media_types,
                           sessions=sessions,
                           current_event=event_filter,
                           current_media_type=media_type_filter,
                           current_session=session_filter)
