"""
Admin routes - Administrative interface for managing the landing page generator service
"""
from flask import render_template, request, redirect, url_for, flash, jsonify
from models import (LandingPage, LandingPageTemplate, PageForm, Lead,
                   PageImage, Translation, db)
from app.utils import require_login, get_user_from_session, save_upload_file
from sqlalchemy import func, desc
from datetime import datetime, timedelta
from . import admin


def require_admin(f):
    """Decorator to require admin privileges"""
    from functools import wraps

    @wraps(f)
    def decorated_function(*args, **kwargs):
        user = get_user_from_session()
        if not user:
            flash('Please log in to access this page.', 'warning')
            return redirect(url_for('main.index'))

        # Check if user is admin/staff
        from sqlalchemy import text
        result = db.session.execute(
            text("SELECT is_staff, is_superuser FROM accounts_customuser WHERE id = :user_id"),
            {'user_id': user.id}
        )
        user_data = result.fetchone()

        if not user_data or (not user_data.is_staff and not user_data.is_superuser):
            flash('You do not have permission to access this page.', 'error')
            return redirect(url_for('main.index'))

        return f(*args, **kwargs)
    return decorated_function


@admin.route('/')
@require_admin
def index():
    """Admin dashboard"""

    # Get statistics
    total_pages = LandingPage.query.count()
    published_pages = LandingPage.query.filter_by(is_published=True).count()
    total_leads = Lead.query.count()
    total_forms = PageForm.query.count()

    # Recent activity
    recent_pages = LandingPage.query.order_by(desc(LandingPage.created_at)).limit(5).all()
    recent_leads = Lead.query.order_by(desc(Lead.created_at)).limit(10).all()

    # Top pages by views
    top_pages = LandingPage.query.order_by(desc(LandingPage.view_count)).limit(10).all()

    # Leads by day (last 30 days)
    thirty_days_ago = datetime.utcnow() - timedelta(days=30)
    leads_by_day = db.session.query(
        func.date(Lead.created_at).label('date'),
        func.count(Lead.id).label('count')
    ).filter(
        Lead.created_at >= thirty_days_ago
    ).group_by(
        func.date(Lead.created_at)
    ).all()

    return render_template('admin/index.html',
                         total_pages=total_pages,
                         published_pages=published_pages,
                         total_leads=total_leads,
                         total_forms=total_forms,
                         recent_pages=recent_pages,
                         recent_leads=recent_leads,
                         top_pages=top_pages,
                         leads_by_day=leads_by_day)


@admin.route('/templates')
@require_admin
def templates():
    """Manage templates"""
    all_templates = LandingPageTemplate.query.order_by(
        LandingPageTemplate.category,
        LandingPageTemplate.name
    ).all()

    return render_template('admin/templates.html', templates=all_templates)


@admin.route('/templates/create', methods=['GET', 'POST'])
@require_admin
def create_template():
    """Create new template"""
    if request.method == 'POST':
        name = request.form.get('name')
        description = request.form.get('description')
        category = request.form.get('category')
        html_structure = request.form.get('html_structure')
        css_styles = request.form.get('css_styles')
        js_code = request.form.get('js_code')

        if not name or not html_structure:
            flash('Name and HTML structure are required', 'error')
            return redirect(url_for('admin.create_template'))

        template = LandingPageTemplate(
            name=name,
            description=description,
            category=category,
            html_structure=html_structure,
            css_styles=css_styles,
            js_code=js_code,
            is_active=request.form.get('is_active') == 'on',
            is_premium=request.form.get('is_premium') == 'on'
        )

        # Handle thumbnail upload
        if 'thumbnail' in request.files:
            file = request.files['thumbnail']
            if file and file.filename:
                user = get_user_from_session()
                file_info = save_upload_file(file, user.id)
                if file_info:
                    template.thumbnail = file_info['file_path']

        template.save()

        flash('Template created successfully!', 'success')
        return redirect(url_for('admin.templates'))

    return render_template('admin/template_form.html', template=None)


@admin.route('/templates/<int:template_id>/edit', methods=['GET', 'POST'])
@require_admin
def edit_template(template_id):
    """Edit template"""
    template = LandingPageTemplate.query.get_or_404(template_id)

    if request.method == 'POST':
        template.name = request.form.get('name', template.name)
        template.description = request.form.get('description', template.description)
        template.category = request.form.get('category', template.category)
        template.html_structure = request.form.get('html_structure', template.html_structure)
        template.css_styles = request.form.get('css_styles', template.css_styles)
        template.js_code = request.form.get('js_code', template.js_code)
        template.is_active = request.form.get('is_active') == 'on'
        template.is_premium = request.form.get('is_premium') == 'on'

        # Handle thumbnail upload
        if 'thumbnail' in request.files:
            file = request.files['thumbnail']
            if file and file.filename:
                user = get_user_from_session()
                file_info = save_upload_file(file, user.id)
                if file_info:
                    template.thumbnail = file_info['file_path']

        db.session.commit()

        flash('Template updated successfully!', 'success')
        return redirect(url_for('admin.templates'))

    return render_template('admin/template_form.html', template=template)


@admin.route('/templates/<int:template_id>/delete', methods=['POST'])
@require_admin
def delete_template(template_id):
    """Delete template"""
    template = LandingPageTemplate.query.get_or_404(template_id)

    # Check if template is in use
    pages_using = LandingPage.query.filter_by(template_id=template.id).count()
    if pages_using > 0:
        flash(f'Cannot delete template: {pages_using} pages are using it', 'error')
        return redirect(url_for('admin.templates'))

    db.session.delete(template)
    db.session.commit()

    flash('Template deleted successfully!', 'success')
    return redirect(url_for('admin.templates'))


@admin.route('/users')
@require_admin
def users():
    """View all users and their stats"""
    from sqlalchemy import text

    # Get users with their page and lead counts
    query = text("""
        SELECT
            u.id,
            u.username,
            u.email,
            u.date_joined,
            u.is_active,
            COUNT(DISTINCT p.id) as page_count,
            COUNT(DISTINCT l.id) as lead_count
        FROM accounts_customuser u
        LEFT JOIN lpg_pages p ON p.user_id = u.id
        LEFT JOIN lpg_leads l ON l.user_id = u.id
        GROUP BY u.id, u.username, u.email, u.date_joined, u.is_active
        ORDER BY u.date_joined DESC
    """)

    result = db.session.execute(query)
    users_data = result.fetchall()

    return render_template('admin/users.html', users=users_data)


@admin.route('/users/<int:user_id>')
@require_admin
def user_detail(user_id):
    """View user details and their pages/leads"""
    from sqlalchemy import text

    # Get user info
    user_query = text("SELECT * FROM accounts_customuser WHERE id = :user_id")
    user_result = db.session.execute(user_query, {'user_id': user_id})
    user = user_result.fetchone()

    if not user:
        flash('User not found', 'error')
        return redirect(url_for('admin.users'))

    # Get user's pages
    pages = LandingPage.query.filter_by(user_id=user_id).order_by(
        desc(LandingPage.created_at)
    ).all()

    # Get user's leads
    leads = Lead.query.filter_by(user_id=user_id).order_by(
        desc(Lead.created_at)
    ).limit(20).all()

    return render_template('admin/user_detail.html',
                         user=user,
                         pages=pages,
                         leads=leads)


@admin.route('/translations')
@require_admin
def translations():
    """Manage translations"""
    # Get all translations
    all_translations = Translation.query.order_by(
        Translation.content_type,
        Translation.content_id,
        Translation.language
    ).all()

    return render_template('admin/translations.html', translations=all_translations)


@admin.route('/images')
@require_admin
def images():
    """Manage uploaded images"""
    all_images = PageImage.query.order_by(desc(PageImage.created_at)).all()

    return render_template('admin/images.html', images=all_images)


@admin.route('/settings', methods=['GET', 'POST'])
@require_admin
def settings():
    """System settings"""
    if request.method == 'POST':
        # Here you could save system-wide settings to a settings table or config file
        flash('Settings updated successfully!', 'success')
        return redirect(url_for('admin.settings'))

    return render_template('admin/settings.html')
