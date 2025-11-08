#!/usr/bin/env python
"""
Initialize Database with Tables and Sample Data
"""
import os
import sys
from app import create_app
from models import (db, LandingPageTemplate, LandingPage, PageForm,
                   FormField, PageSection, Lead)

def create_tables():
    """Create all database tables"""
    print("Creating database tables...")
    db.create_all()
    print("✓ Tables created successfully!")


def create_sample_templates():
    """Create sample landing page templates"""
    print("\nCreating sample templates...")

    templates = [
        {
            'name': 'Simple Lead Capture',
            'category': 'lead-capture',
            'description': 'Clean and simple lead capture page with a form',
            'html_structure': '''
<div class="hero-section" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 100px 20px; text-align: center;">
    <div class="container">
        <h1 style="font-size: 48px; margin-bottom: 20px;">Get Your Free Guide</h1>
        <p style="font-size: 20px; margin-bottom: 30px;">Join thousands who are already succeeding</p>
        <div class="form-container" style="max-width: 500px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px;">
            <!-- FORM PLACEHOLDER -->
        </div>
    </div>
</div>
            ''',
            'css_styles': '''
body { font-family: 'Arial', sans-serif; margin: 0; padding: 0; }
.container { max-width: 1200px; margin: 0 auto; }
input, button { width: 100%; padding: 12px; margin: 8px 0; border-radius: 5px; border: 1px solid #ddd; font-size: 16px; }
button { background: #667eea; color: white; border: none; cursor: pointer; font-weight: bold; }
button:hover { background: #5568d3; }
            ''',
            'is_active': True
        },
        {
            'name': 'Product Launch',
            'category': 'product-launch',
            'description': 'Perfect for launching a new product with features section',
            'html_structure': '''
<div class="hero" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); color: white; padding: 80px 20px; text-align: center;">
    <h1 style="font-size: 56px; margin-bottom: 20px;">Introducing Our New Product</h1>
    <p style="font-size: 24px; margin-bottom: 30px;">Revolutionary. Innovative. Game-changing.</p>
    <button style="background: white; color: #f5576c; padding: 15px 40px; border: none; border-radius: 30px; font-size: 18px; font-weight: bold; cursor: pointer;">Learn More</button>
</div>
<div class="features" style="padding: 80px 20px; text-align: center;">
    <div class="container">
        <h2 style="font-size: 40px; margin-bottom: 50px;">Key Features</h2>
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 30px;">
            <div style="padding: 30px; background: #f8f9fa; border-radius: 10px;">
                <h3>Fast</h3>
                <p>Lightning-quick performance</p>
            </div>
            <div style="padding: 30px; background: #f8f9fa; border-radius: 10px;">
                <h3>Secure</h3>
                <p>Bank-level security</p>
            </div>
            <div style="padding: 30px; background: #f8f9fa; border-radius: 10px;">
                <h3>Easy</h3>
                <p>User-friendly interface</p>
            </div>
        </div>
    </div>
</div>
            ''',
            'css_styles': '''
* { box-sizing: border-box; }
body { font-family: 'Arial', sans-serif; margin: 0; padding: 0; }
.container { max-width: 1200px; margin: 0 auto; }
            ''',
            'is_active': True
        },
        {
            'name': 'Webinar Registration',
            'category': 'webinar',
            'description': 'Webinar registration page with countdown timer',
            'html_structure': '''
<div class="hero" style="background: linear-gradient(135deg, #2193b0 0%, #6dd5ed 100%); color: white; padding: 100px 20px; text-align: center;">
    <div class="container">
        <h1 style="font-size: 48px; margin-bottom: 20px;">Free Live Webinar</h1>
        <p style="font-size: 24px; margin-bottom: 10px;">Learn How to 10x Your Business</p>
        <p style="font-size: 18px; margin-bottom: 30px;">📅 Next Session: [Date & Time]</p>
        <div class="form-container" style="max-width: 600px; margin: 0 auto; background: white; padding: 40px; border-radius: 15px; box-shadow: 0 10px 40px rgba(0,0,0,0.2);">
            <h3 style="color: #333; margin-bottom: 20px;">Reserve Your Spot Now</h3>
            <!-- FORM PLACEHOLDER -->
        </div>
    </div>
</div>
<div class="benefits" style="padding: 60px 20px; background: #f8f9fa; text-align: center;">
    <h2 style="font-size: 36px; margin-bottom: 40px;">What You'll Learn</h2>
    <ul style="list-style: none; padding: 0; max-width: 600px; margin: 0 auto; text-align: left;">
        <li style="padding: 15px 0; border-bottom: 1px solid #ddd;">✓ Strategy #1: Increase conversions</li>
        <li style="padding: 15px 0; border-bottom: 1px solid #ddd;">✓ Strategy #2: Boost engagement</li>
        <li style="padding: 15px 0; border-bottom: 1px solid #ddd;">✓ Strategy #3: Scale your business</li>
    </ul>
</div>
            ''',
            'css_styles': '''
body { font-family: 'Arial', sans-serif; margin: 0; padding: 0; }
.container { max-width: 1200px; margin: 0 auto; }
input { width: 100%; padding: 12px; margin: 8px 0; border-radius: 5px; border: 1px solid #ddd; font-size: 16px; }
button { width: 100%; padding: 15px; margin: 8px 0; border-radius: 5px; background: #2193b0; color: white; border: none; cursor: pointer; font-size: 18px; font-weight: bold; }
button:hover { background: #1a7a94; }
            ''',
            'is_active': True
        }
    ]

    for template_data in templates:
        existing = LandingPageTemplate.query.filter_by(name=template_data['name']).first()
        if not existing:
            template = LandingPageTemplate(**template_data)
            template.save()
            print(f"  ✓ Created template: {template.name}")
        else:
            print(f"  - Template already exists: {template_data['name']}")

    print("✓ Sample templates created!")


def main():
    """Main initialization function"""
    print("=" * 60)
    print("Landing Page Generator - Database Initialization")
    print("=" * 60)

    # Create Flask app
    app = create_app()

    with app.app_context():
        # Create tables
        create_tables()

        # Create sample data
        create_sample_templates()

    print("\n" + "=" * 60)
    print("✓ Database initialization completed successfully!")
    print("=" * 60)
    print("\nYou can now run the application with:")
    print("  python run.py")
    print("\n")


if __name__ == '__main__':
    main()
