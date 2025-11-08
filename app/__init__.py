"""
Landing Page Generator Application Factory
"""
from flask import Flask
from flask_migrate import Migrate
from flask_babel import Babel
from config import config
from models import db

migrate = Migrate()
babel = Babel()


def create_app(config_name='default'):
    """Create and configure Flask application"""
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    config[config_name].init_app(app)

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    babel.init_app(app)

    # Register blueprints
    from app.main import main as main_blueprint
    app.register_blueprint(main_blueprint)

    from app.pages import pages as pages_blueprint
    app.register_blueprint(pages_blueprint, url_prefix='/pages')

    from app.forms import forms as forms_blueprint
    app.register_blueprint(forms_blueprint, url_prefix='/forms')

    from app.leads import leads as leads_blueprint
    app.register_blueprint(leads_blueprint, url_prefix='/leads')

    from app.admin import admin as admin_blueprint
    app.register_blueprint(admin_blueprint, url_prefix='/admin')

    from app.api import api as api_blueprint
    app.register_blueprint(api_blueprint, url_prefix='/api')

    # Register error handlers
    register_error_handlers(app)

    return app


def register_error_handlers(app):
    """Register error handlers"""
    from flask import render_template, jsonify

    @app.errorhandler(404)
    def not_found(error):
        if app.config.get('DEBUG'):
            return jsonify({'error': 'Not found'}), 404
        return render_template('errors/404.html'), 404

    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        if app.config.get('DEBUG'):
            return jsonify({'error': 'Internal server error'}), 500
        return render_template('errors/500.html'), 500

    @app.errorhandler(403)
    def forbidden(error):
        if app.config.get('DEBUG'):
            return jsonify({'error': 'Forbidden'}), 403
        return render_template('errors/403.html'), 403
