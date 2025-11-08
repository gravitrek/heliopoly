#!/usr/bin/env python
"""
Landing Page Generator - Application Entry Point
"""
import os
from app import create_app
from models import db

# Create Flask application
app = create_app(os.getenv('FLASK_ENV', 'development'))

if __name__ == '__main__':
    with app.app_context():
        # Create database tables if they don't exist
        # Note: In production, use Flask-Migrate instead
        db.create_all()

    # Run the application
    app.run(
        host=os.getenv('FLASK_HOST', '0.0.0.0'),
        port=int(os.getenv('FLASK_PORT', 5000)),
        debug=app.config.get('DEBUG', False)
    )
