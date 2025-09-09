from flask import Blueprint, render_template, request
from .models import JobPosting, JobCategory

jobs_bp = Blueprint('jobs', __name__)

@jobs_bp.route('/job_board')
def job_board():
    jobs_query = JobPosting.query.filter_by(is_approved=True, is_active=True)

    category_filter = request.args.get('category')
    job_type_filter = request.args.get('job_type')
    location_filter = request.args.get('location')
    search_query = request.args.get('search')

    if category_filter:
        jobs_query = jobs_query.filter_by(category_id=category_filter)

    if job_type_filter:
        jobs_query = jobs_query.filter_by(job_type=job_type_filter)

    if location_filter:
        jobs_query = jobs_query.filter(JobPosting.location.ilike(f"%{location_filter}%"))

    if search_query:
        search = f"%{search_query}%"
        jobs_query = jobs_query.filter(
            (JobPosting.title.ilike(search)) |
            (JobPosting.company.ilike(search)) |
            (JobPosting.description.ilike(search))
        )

    page = request.args.get('page', 1, type=int)
    jobs_paginated = jobs_query.order_by(JobPosting.id.desc()).paginate(page=page, per_page=12)

    categories = JobCategory.query.all()
    job_types = JobPosting.JOB_TYPES if hasattr(JobPosting, 'JOB_TYPES') else []

    return render_template('jobs/job_board.html',
                           jobs=jobs_paginated,
                           categories=categories,
                           job_types=job_types,
                           current_category=category_filter,
                           current_job_type=job_type_filter,
                           current_location=location_filter,
                           search_query=search_query)
