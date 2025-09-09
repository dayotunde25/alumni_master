from app import db
from datetime import datetime
import json
from users.models import User

class ResourceCategory(db.Model):
    __tablename__ = 'resource_category'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.Text)
    icon = db.Column(db.String(50))

    def __repr__(self):
        return f"<ResourceCategory {self.name}>"

class Resource(db.Model):
    __tablename__ = 'resource'

    RESOURCE_TYPES = ['pdf', 'audio', 'video', 'link', 'image', 'other']

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    resource_type = db.Column(db.String(20), nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey('resource_category.id'), nullable=False)
    file = db.Column(db.String(255))
    external_url = db.Column(db.String(255))
    author = db.Column(db.String(200))
    uploaded_by_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_approved = db.Column(db.Boolean, default=False)
    is_featured = db.Column(db.Boolean, default=False)
    download_count = db.Column(db.Integer, default=0)
    tags = db.Column(db.Text, default='[]')

    category = db.relationship('ResourceCategory', backref='resources')
    uploaded_by = db.relationship('User', backref='uploaded_resources')

    def increment_downloads(self):
        self.download_count += 1
        db.session.commit()

    def get_tags(self):
        try:
            return json.loads(self.tags)
        except (json.JSONDecodeError, TypeError):
            return []

    def set_tags(self, tags_list):
        self.tags = json.dumps(tags_list)

class ResourceDownload(db.Model):
    __tablename__ = 'resource_download'

    id = db.Column(db.Integer, primary_key=True)
    resource_id = db.Column(db.Integer, db.ForeignKey('resource.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    downloaded_at = db.Column(db.DateTime, default=datetime.utcnow)
    ip_address = db.Column(db.String(45))

    resource = db.relationship('Resource', backref='downloads')
    user = db.relationship('User', backref='resource_downloads')

class ResourceRating(db.Model):
    __tablename__ = 'resource_rating'

    RATING_CHOICES = [1, 2, 3, 4, 5]

    id = db.Column(db.Integer, primary_key=True)
    resource_id = db.Column(db.Integer, db.ForeignKey('resource.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    rating = db.Column(db.Integer)
    comment = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    resource = db.relationship('Resource', backref='ratings')
    user = db.relationship('User')

    __table_args__ = (db.UniqueConstraint('resource_id', 'user_id', name='_resource_user_uc'),)

class ResourceBookmark(db.Model):
    __tablename__ = 'resource_bookmark'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    resource_id = db.Column(db.Integer, db.ForeignKey('resource.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship('User', backref='bookmarked_resources')
    resource = db.relationship('Resource', backref='bookmarks')

    __table_args__ = (db.UniqueConstraint('user_id', 'resource_id', name='_user_resource_uc'),)
