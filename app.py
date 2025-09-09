from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_wtf.csrf import CSRFProtect

db = SQLAlchemy()
login_manager = LoginManager()
csrf = CSRFProtect()
migrate = Migrate()

def create_app():
    import os
    app = Flask(__name__)
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'change-me-to-a-secure-random-key')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///db.sqlite3')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    csrf.init_app(app)

    login_manager.login_view = 'users.login'

    @login_manager.user_loader
    def load_user(user_id):
        from users.models import User
        return User.query.get(int(user_id))

    from users.routes import users_bp
    app.register_blueprint(users_bp, url_prefix='/users')

    from dashboard.routes import dashboard_bp
    app.register_blueprint(dashboard_bp, url_prefix='/dashboard')

    from gallery.routes import gallery_bp
    app.register_blueprint(gallery_bp, url_prefix='/gallery')

    from events.routes import events_bp
    app.register_blueprint(events_bp, url_prefix='/events')

    from prayer.routes import prayer_bp
    app.register_blueprint(prayer_bp, url_prefix='/prayer')

    from jobs.routes import jobs_bp
    app.register_blueprint(jobs_bp, url_prefix='/jobs')

    from mentorship.routes import mentorship_bp
    app.register_blueprint(mentorship_bp, url_prefix='/mentorship')

    from resources.routes import resources_bp
    app.register_blueprint(resources_bp, url_prefix='/resources')

    from history.routes import history_bp
    app.register_blueprint(history_bp, url_prefix='/history')

    from datetime import datetime

    @app.route('/')
    def landing():
        return render_template('landing.html', now=datetime.utcnow())

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
