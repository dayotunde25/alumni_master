from app import db
from datetime import datetime
from users.models import User

class JobCategory(db.Model):
    __tablename__ = 'job_category'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.Text)

    def __repr__(self):
        return f"<JobCategory {self.name}>"

class JobPosting(db.Model):
    __tablename__ = 'job_posting'

    JOB_TYPES = ['full_time', 'part_time', 'contract', 'internship', 'volunteer']
    EXPERIENCE_LEVELS = ['entry', 'mid', 'senior', 'executive']

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    company = db.Column(db.String(200), nullable=False)
    location = db.Column(db.String(200), nullable=False)
    job_type = db.Column(db.String(20), nullable=False)
    experience_level = db.Column(db.String(20), nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey('job_category.id'), nullable=False)
    description = db.Column(db.Text, nullable=False)
    requirements = db.Column(db.Text, nullable=False)
    salary_range = db.Column(db.String(100))
    application_deadline = db.Column(db.Date)
    application_url = db.Column(db.String(255))
    contact_email = db.Column(db.String(255))
    contact_phone = db.Column(db.String(20))
    posted_by_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)
    is_approved = db.Column(db.Boolean, default=False)
    views_count = db.Column(db.Integer, default=0)

    category = db.relationship('JobCategory', backref='jobs')
    posted_by = db.relationship('User', backref='job_postings')

    def increment_views(self):
        self.views_count += 1
        db.session.commit()

class JobApplication(db.Model):
    __tablename__ = 'job_application'

    STATUS_CHOICES = ['applied', 'reviewing', 'interview', 'rejected', 'accepted']

    id = db.Column(db.Integer, primary_key=True)
    job_id = db.Column(db.Integer, db.ForeignKey('job_posting.id'), nullable=False)
    applicant_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    cover_letter = db.Column(db.Text)
    resume = db.Column(db.String(255))
    status = db.Column(db.String(20), default='applied')
    applied_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    job = db.relationship('JobPosting', backref='applications')
    applicant = db.relationship('User', backref='job_applications')

    __table_args__ = (db.UniqueConstraint('job_id', 'applicant_id', name='_job_applicant_uc'),)

class SavedJob(db.Model):
    __tablename__ = 'saved_job'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    job_id = db.Column(db.Integer, db.ForeignKey('job_posting.id'), nullable=False)
    saved_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship('User', backref='saved_jobs')
    job = db.relationship('JobPosting', backref='saved_by')

    __table_args__ = (db.UniqueConstraint('user_id', 'job_id', name='_user_job_uc'),)
