from flask import Flask
from config import config
from app.utils.db import init_db
from app.extensions import limiter

def create_app(config_name='default'):
    app = Flask(__name__, template_folder='../templates', static_folder='../static')
    app_config = config[config_name]
    app.config.from_object(app_config)
    if hasattr(app_config, 'init_app'):
        app_config.init_app(app)

    # Initialize database
    with app.app_context():
        init_db(app)

    limiter.init_app(app)

    # Register blueprints
    from app.auth.routes import auth_bp
    from app.assessment.routes import assessment_bp
    from app.results.routes import results_bp
    from app.dashboard.routes import dashboard_bp
    from app.admin.routes import admin_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(assessment_bp)
    app.register_blueprint(results_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(admin_bp)

    return app
