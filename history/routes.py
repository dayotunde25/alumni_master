from flask import Blueprint, render_template, request
from .models import Milestone, HistoryEvent, HistoryCategory

history_bp = Blueprint('history', __name__)

@history_bp.route('/fellowship_history')
def fellowship_history():
    featured_milestones = Milestone.query.filter_by(is_approved=True, is_featured=True).limit(6).all()
    recent_events = HistoryEvent.query.filter_by(is_approved=True).limit(8).all()
    categories = HistoryCategory.query.all()

    return render_template('history/fellowship_history.html',
                           featured_milestones=featured_milestones,
                           recent_events=recent_events,
                           categories=categories)
