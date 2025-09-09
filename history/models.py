from app import db
from datetime import datetime
from users.models import User

class HistoryCategory(db.Model):
    __tablename__ = 'history_category'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.Text)
    color = db.Column(db.String(7), default='#28a745')
    icon = db.Column(db.String(50))

    def __repr__(self):
        return f"<HistoryCategory {self.name}>"

class HistoryEvent(db.Model):
    __tablename__ = 'history_event'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey('history_category.id'), nullable=False)
    event_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date)
    location = db.Column(db.String(200))
    image = db.Column(db.String(255))
    created_by_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_approved = db.Column(db.Boolean, default=False)
    is_featured = db.Column(db.Boolean, default=False)

    category = db.relationship('HistoryCategory', backref='events')
    created_by = db.relationship('User', backref='history_events')

    @property
    def year(self):
        return self.event_date.year

class ExecutiveHistory(db.Model):
    __tablename__ = 'executive_history'

    POSITION_CHOICES = ['president', 'vice_president', 'secretary', 'treasurer', 'financial_secretary', 'publicity_secretary', 'social_secretary', 'welfare_secretary', 'chaplain', 'provost', 'assistant_secretary', 'ex_officio']

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    position = db.Column(db.String(50), nullable=False)
    session = db.Column(db.String(20))
    start_year = db.Column(db.Integer)
    end_year = db.Column(db.Integer)
    photo = db.Column(db.String(255))
    bio = db.Column(db.Text)
    achievements = db.Column(db.Text)
    current_occupation = db.Column(db.String(200))
    contact_info = db.Column(db.Text)
    created_by_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_approved = db.Column(db.Boolean, default=False)

    created_by = db.relationship('User', backref='executive_histories')

class Milestone(db.Model):
    __tablename__ = 'milestone'

    MILESTONE_TYPES = ['founding', 'anniversary', 'revival', 'achievement', 'expansion', 'partnership', 'award', 'other']

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    milestone_type = db.Column(db.String(20), nullable=False)
    date = db.Column(db.Date, nullable=False)
    image = db.Column(db.String(255))
    created_by_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_approved = db.Column(db.Boolean, default=False)
    is_featured = db.Column(db.Boolean, default=False)

    created_by = db.relationship('User', backref='milestones')

class HistoryContribution(db.Model):
    __tablename__ = 'history_contribution'

    id = db.Column(db.Integer, primary_key=True)
    contributor_name = db.Column(db.String(200), nullable=False)
    contributor_email = db.Column(db.String(255))
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    supporting_documents = db.Column(db.String(255))
    images = db.Column(db.String(255))
    submitted_by_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    submitted_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_reviewed = db.Column(db.Boolean, default=False)
    reviewer_notes = db.Column(db.Text)

    submitted_by = db.relationship('User', backref='history_contributions')
