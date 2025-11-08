"""
API routes - RESTful API for form submissions and integrations
"""
from flask import request, jsonify
from models import LandingPage, PageForm, FormField, Lead, PageImage, db
from app.utils import save_upload_file
from . import api


@api.route('/submit/<slug>', methods=['POST'])
def submit_form(slug):
    """Submit a form on a landing page"""

    # Get the page
    page = LandingPage.query.filter_by(slug=slug, is_published=True, is_active=True).first()
    if not page:
        return jsonify({'error': 'Page not found'}), 404

    # Get form data
    form_data = request.get_json() if request.is_json else request.form.to_dict()

    # Get form ID if provided
    form_id = form_data.get('form_id') or request.args.get('form_id')

    form = None
    if form_id:
        form = PageForm.query.filter_by(id=form_id, page_id=page.id, is_active=True).first()

    # Validate required fields if form exists
    if form:
        errors = {}
        for field in form.fields.filter_by(is_active=True):
            if field.is_required and not form_data.get(field.field_name):
                errors[field.field_name] = f"{field.label} is required"

            # Additional validation
            field_value = form_data.get(field.field_name)
            if field_value:
                # Min length
                if field.min_length and len(str(field_value)) < field.min_length:
                    errors[field.field_name] = f"{field.label} must be at least {field.min_length} characters"

                # Max length
                if field.max_length and len(str(field_value)) > field.max_length:
                    errors[field.field_name] = f"{field.label} must not exceed {field.max_length} characters"

                # Pattern validation
                if field.validation_pattern:
                    import re
                    if not re.match(field.validation_pattern, str(field_value)):
                        error_msg = field.validation_message or f"{field.label} format is invalid"
                        errors[field.field_name] = error_msg

        if errors:
            return jsonify({'error': 'Validation failed', 'errors': errors}), 400

    # Get language from form data or request
    language = form_data.get('language') or request.args.get('lang') or page.language

    # Save lead
    lead = Lead(
        page_id=page.id,
        form_id=form.id if form else None,
        user_id=page.user_id,
        data=form_data,
        language=language,
        ip_address=request.remote_addr,
        user_agent=request.headers.get('User-Agent'),
        referrer=request.referrer
    )
    db.session.add(lead)

    # Increment conversion count
    page.increment_conversions()

    db.session.commit()

    # Prepare response
    response = {
        'success': True,
        'message': form.success_message if form else 'Thank you for your submission!'
    }

    if form and form.redirect_url:
        response['redirect_url'] = form.redirect_url

    # TODO: Send notification email if configured
    # if form and form.notification_email:
    #     send_notification_email(form.notification_email, lead)

    return jsonify(response), 200


@api.route('/pages/<slug>', methods=['GET'])
def get_page(slug):
    """Get page data via API"""
    page = LandingPage.query.filter_by(slug=slug, is_published=True, is_active=True).first()
    if not page:
        return jsonify({'error': 'Page not found'}), 404

    # Get language
    language = request.args.get('lang', page.language)

    # Prepare page data
    page_data = {
        'id': page.id,
        'title': page.title,
        'slug': page.slug,
        'description': page.description,
        'language': page.language,
        'html_content': page.html_content,
        'css_content': page.css_content,
        'meta_title': page.meta_title,
        'meta_description': page.meta_description,
        'view_count': page.view_count,
        'conversion_count': page.conversion_count,
        'conversion_rate': page.conversion_rate
    }

    # Get forms
    forms = []
    for form in page.forms.filter_by(is_active=True):
        form_data = {
            'id': form.id,
            'name': form.name,
            'description': form.description,
            'submit_button_text': form.submit_button_text,
            'fields': []
        }

        for field in form.fields.filter_by(is_active=True).order_by(FormField.order):
            field_data = {
                'id': field.id,
                'label': field.label,
                'field_name': field.field_name,
                'field_type': field.field_type,
                'placeholder': field.placeholder,
                'is_required': field.is_required,
                'options': field.options
            }
            form_data['fields'].append(field_data)

        forms.append(form_data)

    page_data['forms'] = forms

    return jsonify(page_data), 200


@api.route('/upload', methods=['POST'])
def upload_image():
    """Upload image via API"""

    # Check for user authentication
    # TODO: Implement proper API authentication
    user_id = request.form.get('user_id')
    if not user_id:
        return jsonify({'error': 'Authentication required'}), 401

    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400

    file = request.files['file']
    if not file or not file.filename:
        return jsonify({'error': 'No file selected'}), 400

    # Save file
    file_info = save_upload_file(file, user_id)
    if not file_info:
        return jsonify({'error': 'Invalid file type or upload failed'}), 400

    # Save to database
    image = PageImage(
        user_id=user_id,
        filename=file_info['filename'],
        original_filename=file_info['original_filename'],
        file_path=file_info['file_path'],
        file_size=file_info['file_size'],
        mime_type=file_info['mime_type'],
        width=file_info['width'],
        height=file_info['height']
    )
    db.session.add(image)
    db.session.commit()

    # Return image data
    from app.utils import get_file_url
    return jsonify({
        'success': True,
        'image': {
            'id': image.id,
            'filename': image.filename,
            'url': get_file_url(image.file_path),
            'width': image.width,
            'height': image.height
        }
    }), 200


@api.route('/templates', methods=['GET'])
def get_templates():
    """Get available templates"""
    from models import LandingPageTemplate

    templates = LandingPageTemplate.query.filter_by(is_active=True).all()

    templates_data = []
    for template in templates:
        templates_data.append({
            'id': template.id,
            'name': template.name,
            'slug': template.slug,
            'description': template.description,
            'category': template.category,
            'is_premium': template.is_premium,
            'thumbnail': template.thumbnail
        })

    return jsonify({'templates': templates_data}), 200
