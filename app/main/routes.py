"""
Main routes - Public pages and landing page viewing
"""
from flask import render_template, abort, request, jsonify
from models import LandingPage, LandingPageTemplate, db
from . import main


@main.route('/')
def index():
    """Home page"""
    return render_template('main/index.html')


@main.route('/p/<slug>')
def view_page(slug):
    """View a published landing page"""
    page = LandingPage.query.filter_by(slug=slug, is_published=True, is_active=True).first_or_404()

    # Increment view count
    page.increment_views()

    # Get language from query parameter or use page's default language
    language = request.args.get('lang', page.language)

    return render_template('main/landing_page.html', page=page, language=language)


@main.route('/templates')
def templates():
    """Browse available templates"""
    templates = LandingPageTemplate.query.filter_by(is_active=True).order_by(
        LandingPageTemplate.category, LandingPageTemplate.name
    ).all()

    return render_template('main/templates.html', templates=templates)


@main.route('/templates/<slug>')
def template_preview(slug):
    """Preview a template"""
    template = LandingPageTemplate.query.filter_by(slug=slug, is_active=True).first_or_404()
    return render_template('main/template_preview.html', template=template)
