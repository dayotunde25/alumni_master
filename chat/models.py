from app import db
from datetime import datetime
from users.models import User

chatroom_participants = db.Table('chatroom_participants',
    db.Column('chatroom_id', db.Integer, db.ForeignKey('chat_room.id'), primary_key=True),
    db.Column('user_id', db.Integer, db.ForeignKey('user.id'), primary_key=True)
)

class ChatRoom(db.Model):
    __tablename__ = 'chat_room'

    id = db.Column(db.Integer, primary_key=True)
    ROOM_TYPES = ['private', 'group', 'broadcast']
    name = db.Column(db.String(100), nullable=False)
    room_type = db.Column(db.String(10), nullable=False)
    participants = db.relationship('User', secondary=chatroom_participants, backref='chat_rooms')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)

class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    room_id = db.Column(db.Integer, db.ForeignKey('chat_room.id'), nullable=False)
    sender_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    content = db.Column(db.Text, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    is_read = db.Column(db.Boolean, default=False)

    room = db.relationship('ChatRoom', backref=db.backref('messages', lazy=True))
    sender = db.relationship('User')
