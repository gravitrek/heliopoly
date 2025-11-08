"""
Forms routes - Form creation and management
"""
from flask import render_template, request, redirect, url_for, flash, jsonify
from models import PageForm, FormField, LandingPage, db
from app.utils import require_login, get_user_from_session, auto_translate_content
from . import forms


@forms.route('/')
@require_login
def index():
    """List user's forms"""
    user = get_user_from_session()

    # Get user's forms
    user_forms = PageForm.query.filter_by(user_id=user.id).order_by(
        PageForm.updated_at.desc()
    ).all()

    return render_template('forms/index.html', forms=user_forms)


@forms.route('/create', methods=['GET', 'POST'])
@require_login
def create():
    """Create a new form"""
    user = get_user_from_session()

    if request.method == 'POST':
        name = request.form.get('name')
        page_id = request.form.get('page_id')
        language = request.form.get('language', 'en')
        description = request.form.get('description')

        # Validate
        if not name:
            flash('Form name is required', 'error')
            return redirect(url_for('forms.create'))

        # Verify page belongs to user
        if page_id:
            page = LandingPage.query.filter_by(id=page_id, user_id=user.id).first()
            if not page:
                flash('Invalid page selected', 'error')
                return redirect(url_for('forms.create'))

        # Create form
        form = PageForm(
            user_id=user.id,
            page_id=page_id if page_id else None,
            name=name,
            description=description,
            language=language,
            submit_button_text=request.form.get('submit_button_text', 'Submit'),
            success_message=request.form.get('success_message', 'Thank you for your submission!'),
            notification_email=request.form.get('notification_email')
        )
        db.session.add(form)
        db.session.commit()

        # Auto-translate if requested
        if request.form.get('auto_translate'):
            auto_translate_content('form', form.id, {
                'name': form.name,
                'description': form.description,
                'submit_button_text': form.submit_button_text,
                'success_message': form.success_message
            }, language)

        flash('Form created successfully!', 'success')
        return redirect(url_for('forms.edit', form_id=form.id))

    # GET - show create form
    user_pages = LandingPage.query.filter_by(user_id=user.id).all()
    return render_template('forms/create.html', pages=user_pages)


@forms.route('/<int:form_id>')
@require_login
def view(form_id):
    """View form details"""
    user = get_user_from_session()
    form = PageForm.query.filter_by(id=form_id, user_id=user.id).first_or_404()

    return render_template('forms/view.html', form=form)


@forms.route('/<int:form_id>/edit', methods=['GET', 'POST'])
@require_login
def edit(form_id):
    """Edit form"""
    user = get_user_from_session()
    form = PageForm.query.filter_by(id=form_id, user_id=user.id).first_or_404()

    if request.method == 'POST':
        form.name = request.form.get('name', form.name)
        form.description = request.form.get('description', form.description)
        form.language = request.form.get('language', form.language)
        form.submit_button_text = request.form.get('submit_button_text', form.submit_button_text)
        form.success_message = request.form.get('success_message', form.success_message)
        form.redirect_url = request.form.get('redirect_url', form.redirect_url)
        form.notification_email = request.form.get('notification_email', form.notification_email)
        form.button_color = request.form.get('button_color', form.button_color)
        form.button_text_color = request.form.get('button_text_color', form.button_text_color)

        db.session.commit()

        flash('Form updated successfully!', 'success')
        return redirect(url_for('forms.edit', form_id=form.id))

    return render_template('forms/edit.html', form=form)


@forms.route('/<int:form_id>/delete', methods=['POST'])
@require_login
def delete(form_id):
    """Delete form"""
    user = get_user_from_session()
    form = PageForm.query.filter_by(id=form_id, user_id=user.id).first_or_404()

    db.session.delete(form)
    db.session.commit()

    flash('Form deleted successfully!', 'success')
    return redirect(url_for('forms.index'))


@forms.route('/<int:form_id>/fields/add', methods=['POST'])
@require_login
def add_field(form_id):
    """Add field to form"""
    user = get_user_from_session()
    form = PageForm.query.filter_by(id=form_id, user_id=user.id).first_or_404()

    label = request.form.get('label')
    field_name = request.form.get('field_name')
    field_type = request.form.get('field_type', 'text')

    if not label or not field_name:
        flash('Label and field name are required', 'error')
        return redirect(url_for('forms.edit', form_id=form.id))

    field = FormField(
        form_id=form.id,
        label=label,
        field_name=field_name,
        field_type=field_type,
        placeholder=request.form.get('placeholder'),
        is_required=request.form.get('is_required') == 'on',
        order=form.fields.count()
    )

    # Add validation
    if request.form.get('min_length'):
        field.min_length = int(request.form.get('min_length'))
    if request.form.get('max_length'):
        field.max_length = int(request.form.get('max_length'))
    if request.form.get('validation_pattern'):
        field.validation_pattern = request.form.get('validation_pattern')
    if request.form.get('validation_message'):
        field.validation_message = request.form.get('validation_message')

    # Add options for select/radio/checkbox
    if field_type in ['select', 'radio', 'checkbox']:
        options_text = request.form.get('options', '')
        if options_text:
            field.options = [opt.strip() for opt in options_text.split(',')]

    db.session.add(field)
    db.session.commit()

    flash('Field added successfully!', 'success')
    return redirect(url_for('forms.edit', form_id=form.id))


@forms.route('/<int:form_id>/fields/<int:field_id>/edit', methods=['POST'])
@require_login
def edit_field(form_id, field_id):
    """Edit form field"""
    user = get_user_from_session()
    form = PageForm.query.filter_by(id=form_id, user_id=user.id).first_or_404()
    field = FormField.query.filter_by(id=field_id, form_id=form.id).first_or_404()

    field.label = request.form.get('label', field.label)
    field.field_name = request.form.get('field_name', field.field_name)
    field.field_type = request.form.get('field_type', field.field_type)
    field.placeholder = request.form.get('placeholder', field.placeholder)
    field.is_required = request.form.get('is_required') == 'on'

    # Update validation
    field.min_length = int(request.form.get('min_length')) if request.form.get('min_length') else None
    field.max_length = int(request.form.get('max_length')) if request.form.get('max_length') else None
    field.validation_pattern = request.form.get('validation_pattern')
    field.validation_message = request.form.get('validation_message')

    # Update options
    if field.field_type in ['select', 'radio', 'checkbox']:
        options_text = request.form.get('options', '')
        if options_text:
            field.options = [opt.strip() for opt in options_text.split(',')]

    db.session.commit()

    flash('Field updated successfully!', 'success')
    return redirect(url_for('forms.edit', form_id=form.id))


@forms.route('/<int:form_id>/fields/<int:field_id>/delete', methods=['POST'])
@require_login
def delete_field(form_id, field_id):
    """Delete form field"""
    user = get_user_from_session()
    form = PageForm.query.filter_by(id=form_id, user_id=user.id).first_or_404()
    field = FormField.query.filter_by(id=field_id, form_id=form.id).first_or_404()

    db.session.delete(field)
    db.session.commit()

    flash('Field deleted successfully!', 'success')
    return redirect(url_for('forms.edit', form_id=form.id))


@forms.route('/<int:form_id>/fields/reorder', methods=['POST'])
@require_login
def reorder_fields(form_id):
    """Reorder form fields"""
    user = get_user_from_session()
    form = PageForm.query.filter_by(id=form_id, user_id=user.id).first_or_404()

    field_order = request.json.get('field_order', [])

    for index, field_id in enumerate(field_order):
        field = FormField.query.filter_by(id=field_id, form_id=form.id).first()
        if field:
            field.order = index

    db.session.commit()

    return jsonify({'success': True})
