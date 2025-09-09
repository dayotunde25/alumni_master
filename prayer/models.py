from app import db
from datetime import datetime
from users.models import User

class PrayerRequest(db.Model):
    __tablename__ = 'prayer_request'

    id = db.Column(db.Integer, primary_key=True)
    CATEGORY_CHOICES = ['personal', 'family', 'health', 'financial', 'spiritual', 'fellowship', 'other']
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(20), default='personal')
    requested_by_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_answered = db.Column(db.Boolean, default=False)
    is_anonymous = db.Column(db.Boolean, default=False)
    is_approved = db.Column(db.Boolean, default=False)

    requested_by = db.relationship('User', backref='prayer_requests')

    @property
    def prayer_count(self):
        return len(self.prayers)

class Prayer(db.Model):
    __tablename__ = 'prayer'

    id = db.Column(db.Integer, primary_key=True)
    prayer_request_id = db.Column(db.Integer, db.ForeignKey('prayer_request.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    prayer_request = db.relationship('PrayerRequest', backref=db.backref('prayers', lazy=True))
    user = db.relationship('User')

    __table_args__ = (db.UniqueConstraint('prayer_request_id', 'user_id', name='_prayer_request_user_uc'),)

class PrayerComment(db.Model):
    __tablename__ = 'prayer_comment'

    id = db.Column(db.Integer, primary_key=True)
    prayer_request_id = db.Column(db.Integer, db.ForeignKey('prayer_request.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    prayer_request = db.relationship('PrayerRequest', backref=db.backref('comments', lazy=True))
    user = db.relationship('User')

class Testimony(db.Model):
    __tablename__ = 'testimony'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    author_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_anonymous = db.Column(db.Boolean, default=False)
    is_approved = db.Column(db.Boolean, default=False)

    author = db.relationship('User', backref='testimonies')

class TestimonyLike(db.Model):
    __tablename__ = 'testimony_like'

    id = db.Column(db.Integer, primary_key=True)
    testimony_id = db.Column(db.Integer, db.ForeignKey('testimony.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    testimony = db.relationship('Testimony', backref=db.backref('likes', lazy=True))
    user = db.relationship('User')

    __table_args__ = (db.UniqueConstraint('testimony_id', 'user_id', name='_testimony_user_uc'),)
