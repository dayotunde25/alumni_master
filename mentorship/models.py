from app import db
from datetime import datetime
import json
from users.models import User

class MentorProfile(db.Model):
    __tablename__ = 'mentor_profile'

    EXPERTISE_AREAS = ['academic', 'career', 'spiritual', 'leadership', 'entrepreneurship', 'technology', 'finance', 'health', 'relationships', 'ministry']

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), unique=True, nullable=False)
    bio = db.Column(db.Text)
    expertise_areas = db.Column(db.Text, default='[]')
    years_of_experience = db.Column(db.Integer)
    availability = db.Column(db.Text)
    max_mentees = db.Column(db.Integer, default=3)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = db.relationship('User', backref=db.backref('mentor_profile', uselist=False))

    def get_expertise_areas(self):
        try:
            return json.loads(self.expertise_areas)
        except (json.JSONDecodeError, TypeError):
            return []

    def set_expertise_areas(self, areas_list):
        self.expertise_areas = json.dumps(areas_list)

    @property
    def current_mentees_count(self):
        return len([m for m in self.mentorships if m.status == 'active'])

    @property
    def can_accept_mentees(self):
        return self.is_active and self.current_mentees_count < self.max_mentees

class MentorshipRequest(db.Model):
    __tablename__ = 'mentorship_request'

    STATUS_CHOICES = ['pending', 'accepted', 'declined', 'cancelled']

    id = db.Column(db.Integer, primary_key=True)
    mentee_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    mentor_id = db.Column(db.Integer, db.ForeignKey('mentor_profile.id'), nullable=False)
    message = db.Column(db.Text)
    area_of_interest = db.Column(db.String(50))
    status = db.Column(db.String(20), default='pending')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    response_message = db.Column(db.Text)

    mentee = db.relationship('User', backref='mentorship_requests')
    mentor = db.relationship('MentorProfile', backref='requests')

    __table_args__ = (db.Index('ix_mentorship_request_created_at', 'created_at'),)

class Mentorship(db.Model):
    __tablename__ = 'mentorship'

    STATUS_CHOICES = ['active', 'completed', 'paused', 'terminated']

    id = db.Column(db.Integer, primary_key=True)
    mentor_id = db.Column(db.Integer, db.ForeignKey('mentor_profile.id'), nullable=False)
    mentee_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    area_of_focus = db.Column(db.String(50))
    goals = db.Column(db.Text)
    status = db.Column(db.String(20), default='active')
    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    mentor = db.relationship('MentorProfile', backref='mentorships')
    mentee = db.relationship('User', backref='mentorships')

    __table_args__ = (db.UniqueConstraint('mentor_id', 'mentee_id', name='_mentor_mentee_uc'),)

class MentorshipSession(db.Model):
    __tablename__ = 'mentorship_session'

    SESSION_TYPES = ['video_call', 'phone_call', 'in_person', 'email', 'chat']

    id = db.Column(db.Integer, primary_key=True)
    mentorship_id = db.Column(db.Integer, db.ForeignKey('mentorship.id'), nullable=False)
    session_type = db.Column(db.String(20))
    scheduled_date = db.Column(db.DateTime)
    duration_minutes = db.Column(db.Integer, default=60)
    notes = db.Column(db.Text)
    is_completed = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    mentorship = db.relationship('Mentorship', backref='sessions')

class MentorshipFeedback(db.Model):
    __tablename__ = 'mentorship_feedback'

    RATING_CHOICES = [1, 2, 3, 4, 5]

    id = db.Column(db.Integer, primary_key=True)
    mentorship_id = db.Column(db.Integer, db.ForeignKey('mentorship.id'), nullable=False)
    given_by_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    rating = db.Column(db.Integer)
    comment = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    mentorship = db.relationship('Mentorship', backref='feedback')
    given_by = db.relationship('User')

    __table_args__ = (db.UniqueConstraint('mentorship_id', 'given_by_id', name='_mentorship_given_by_uc'),)
