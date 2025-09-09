from app import db
from datetime import date
from users.models import User

class BirthdayNotification(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    date_sent = db.Column(db.Date, default=date.today)
    notification_type = db.Column(db.String(20), default='birthday')

    user = db.relationship('User', backref='birthday_notifications')
