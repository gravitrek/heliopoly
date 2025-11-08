"""
Pages routes - Page creation and management
"""
from flask import render_template, request, redirect, url_for, flash, jsonify
from models import LandingPage, LandingPageTemplate, PageSection, db
from app.utils import require_login, get_user_from_session, auto_translate_content
from . import pages


@pages.route('/')
@require_login
def index():
    """List user's pages"""
    user = get_user_from_session()

    # Get user's pages
    user_pages = LandingPage.query.filter_by(user_id=user.id).order_by(
        LandingPage.updated_at.desc()
    ).all()

    return render_template('pages/index.html', pages=user_pages)


@pages.route('/create', methods=['GET', 'POST'])
@require_login
def create():
    """Create a new page"""
    user = get_user_from_session()

    if request.method == 'POST':
        title = request.form.get('title')
        template_id = request.form.get('template_id')
        language = request.form.get('language', 'en')
        description = request.form.get('description')

        # Validate
        if not title:
            flash('Page title is required', 'error')
            return redirect(url_for('pages.create'))

        # Create page
        page = LandingPage(
            user_id=user.id,
            template_id=template_id if template_id else None,
            title=title,
            description=description,
            language=language
        )

        # If template selected, copy template content
        if template_id:
            template = LandingPageTemplate.query.get(template_id)
            if template:
                page.html_content = template.html_structure
                page.css_content = template.css_styles
                page.js_content = template.js_code

        page.save()

        # Auto-translate if requested
        if request.form.get('auto_translate'):
            auto_translate_content('page', page.id, {
                'title': page.title,
                'description': page.description
            }, language)

        flash('Page created successfully!', 'success')
        return redirect(url_for('pages.edit', page_id=page.id))

    # GET - show create form
    templates = LandingPageTemplate.query.filter_by(is_active=True).all()
    return render_template('pages/create.html', templates=templates)


@pages.route('/<int:page_id>')
@require_login
def view(page_id):
    """View page details"""
    user = get_user_from_session()
    page = LandingPage.query.filter_by(id=page_id, user_id=user.id).first_or_404()

    return render_template('pages/view.html', page=page)


@pages.route('/<int:page_id>/edit', methods=['GET', 'POST'])
@require_login
def edit(page_id):
    """Edit page"""
    user = get_user_from_session()
    page = LandingPage.query.filter_by(id=page_id, user_id=user.id).first_or_404()

    if request.method == 'POST':
        page.title = request.form.get('title', page.title)
        page.description = request.form.get('description', page.description)
        page.language = request.form.get('language', page.language)
        page.html_content = request.form.get('html_content', page.html_content)
        page.css_content = request.form.get('css_content', page.css_content)
        page.js_content = request.form.get('js_content', page.js_content)

        # SEO fields
        page.meta_title = request.form.get('meta_title')
        page.meta_description = request.form.get('meta_description')
        page.meta_keywords = request.form.get('meta_keywords')

        db.session.commit()

        flash('Page updated successfully!', 'success')
        return redirect(url_for('pages.edit', page_id=page.id))

    return render_template('pages/edit.html', page=page)


@pages.route('/<int:page_id>/publish', methods=['POST'])
@require_login
def publish(page_id):
    """Publish page"""
    user = get_user_from_session()
    page = LandingPage.query.filter_by(id=page_id, user_id=user.id).first_or_404()

    page.publish()
    flash('Page published successfully!', 'success')

    return redirect(url_for('pages.view', page_id=page.id))


@pages.route('/<int:page_id>/unpublish', methods=['POST'])
@require_login
def unpublish(page_id):
    """Unpublish page"""
    user = get_user_from_session()
    page = LandingPage.query.filter_by(id=page_id, user_id=user.id).first_or_404()

    page.unpublish()
    flash('Page unpublished successfully!', 'success')

    return redirect(url_for('pages.view', page_id=page.id))


@pages.route('/<int:page_id>/delete', methods=['POST'])
@require_login
def delete(page_id):
    """Delete page"""
    user = get_user_from_session()
    page = LandingPage.query.filter_by(id=page_id, user_id=user.id).first_or_404()

    db.session.delete(page)
    db.session.commit()

    flash('Page deleted successfully!', 'success')
    return redirect(url_for('pages.index'))


@pages.route('/<int:page_id>/duplicate', methods=['POST'])
@require_login
def duplicate(page_id):
    """Duplicate a page"""
    user = get_user_from_session()
    original_page = LandingPage.query.filter_by(id=page_id, user_id=user.id).first_or_404()

    # Create duplicate
    new_page = LandingPage(
        user_id=user.id,
        template_id=original_page.template_id,
        title=f"{original_page.title} (Copy)",
        description=original_page.description,
        language=original_page.language,
        html_content=original_page.html_content,
        css_content=original_page.css_content,
        js_content=original_page.js_content,
        is_published=False
    )
    new_page.save()

    # Duplicate sections
    for section in original_page.sections:
        new_section = PageSection(
            page_id=new_page.id,
            name=section.name,
            section_type=section.section_type,
            order=section.order,
            content=section.content,
            html_content=section.html_content,
            css_classes=section.css_classes,
            is_active=section.is_active,
            background_color=section.background_color,
            background_image=section.background_image
        )
        db.session.add(new_section)

    db.session.commit()

    flash('Page duplicated successfully!', 'success')
    return redirect(url_for('pages.edit', page_id=new_page.id))


@pages.route('/<int:page_id>/sections/add', methods=['POST'])
@require_login
def add_section(page_id):
    """Add section to page"""
    user = get_user_from_session()
    page = LandingPage.query.filter_by(id=page_id, user_id=user.id).first_or_404()

    section_type = request.form.get('section_type', 'text')
    name = request.form.get('name', f'Section {page.sections.count() + 1}')

    section = PageSection(
        page_id=page.id,
        name=name,
        section_type=section_type,
        order=page.sections.count()
    )
    db.session.add(section)
    db.session.commit()

    flash('Section added successfully!', 'success')
    return redirect(url_for('pages.edit', page_id=page.id))


@pages.route('/<int:page_id>/sections/<int:section_id>/delete', methods=['POST'])
@require_login
def delete_section(page_id, section_id):
    """Delete section"""
    user = get_user_from_session()
    page = LandingPage.query.filter_by(id=page_id, user_id=user.id).first_or_404()

    section = PageSection.query.filter_by(id=section_id, page_id=page.id).first_or_404()
    db.session.delete(section)
    db.session.commit()

    flash('Section deleted successfully!', 'success')
    return redirect(url_for('pages.edit', page_id=page.id))
