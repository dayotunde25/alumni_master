from flask import Blueprint, render_template, request
from .models import Resource, ResourceCategory

resources_bp = Blueprint('resources', __name__)

@resources_bp.route('/resource_hub')
def resource_hub():
    resources_query = Resource.query.filter_by(is_approved=True)

    category_filter = request.args.get('category')
    resource_type_filter = request.args.get('resource_type')
    search_query = request.args.get('search')

    if category_filter:
        resources_query = resources_query.filter_by(category_id=category_filter)

    if resource_type_filter:
        resources_query = resources_query.filter_by(resource_type=resource_type_filter)

    if search_query:
        search = f"%{search_query}%"
        resources_query = resources_query.filter(
            (Resource.title.ilike(search)) |
            (Resource.description.ilike(search)) |
            (Resource.author.ilike(search)) |
            (Resource.tags.ilike(search))
        )

    page = request.args.get('page', 1, type=int)
    resources_paginated = resources_query.order_by(Resource.id.desc()).paginate(page=page, per_page=12)

    categories = ResourceCategory.query.all()
    resource_types = Resource.RESOURCE_TYPES if hasattr(Resource, 'RESOURCE_TYPES') else []
    featured_resources = Resource.query.filter_by(is_approved=True, is_featured=True).limit(6).all()

    return render_template('resources/resource_hub.html',
                           resources=resources_paginated,
                           categories=categories,
                           resource_types=resource_types,
                           featured_resources=featured_resources,
                           current_category=category_filter,
                           current_resource_type=resource_type_filter,
                           search_query=search_query)
